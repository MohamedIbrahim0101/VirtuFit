import express from 'express';
import fs from 'fs';
import path from 'path';
import {fileURLToPath} from 'url';
import {createServer as createViteServer} from 'vite';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

interface TransferRecord {
  imageData: string;
  createdAt: number;
}

const TRANSFER_TTL_MS = 15 * 60 * 1000;
const SESSION_ID_RE = /^[a-zA-Z0-9_-]{4,48}$/;
const IMAGE_DATA_RE = /^data:image\/(jpeg|jpg|png|webp);base64,[A-Za-z0-9+/=]+$/;
const transfers = new Map<string, TransferRecord>();

function pruneExpiredTransfers() {
  const now = Date.now();
  for (const [key, entry] of transfers.entries()) {
    if (now - entry.createdAt > TRANSFER_TTL_MS) {
      transfers.delete(key);
    }
  }
}

async function startServer() {
  const app = express();
  const PORT = 3000;

  app.use(express.json({limit: '2mb'}));

  app.post('/api/transfers/:sessionId', (req, res) => {
    pruneExpiredTransfers();
    const {sessionId} = req.params;
    if (!SESSION_ID_RE.test(sessionId)) {
      res.status(400).json({error: 'Invalid transfer session identifier.'});
      return;
    }

    const imageData = req.body?.imageData;
    if (
      typeof imageData !== 'string' ||
      imageData.length > 1_600_000 ||
      !IMAGE_DATA_RE.test(imageData)
    ) {
      res.status(400).json({error: 'Invalid or oversized image payload.'});
      return;
    }

    transfers.set(sessionId, {
      imageData,
      createdAt: Date.now(),
    });

    res.status(200).json({ok: true, sessionId});
  });

  app.get('/api/transfers/:sessionId', (req, res) => {
    pruneExpiredTransfers();
    const {sessionId} = req.params;
    if (!SESSION_ID_RE.test(sessionId)) {
      res.status(400).json({error: 'Invalid transfer session identifier.'});
      return;
    }

    const record = transfers.get(sessionId);
    if (!record) {
      res.status(200).json({pending: true});
      return;
    }

    transfers.delete(sessionId);
    res.status(200).json({
      pending: false,
      imageData: record.imageData,
      createdAt: record.createdAt,
    });
  });

  app.get('/virtufit.zip', (_req, res) => {
    const zipPath = path.resolve(__dirname, 'virtufit.zip');
    if (fs.existsSync(zipPath)) {
      res.download(zipPath, 'virtufit.zip');
    } else {
      res.status(404).json({error: 'Zip archive not found.'});
    }
  });

  if (process.env.NODE_ENV !== 'production') {
    const vite = await createViteServer({
      server: {middlewareMode: true},
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distPath = path.resolve(__dirname, 'dist');
    app.use(express.static(distPath));
    app.get('*', (_req, res) => {
      const indexFile = path.join(distPath, 'index.html');
      if (fs.existsSync(indexFile)) {
        res.sendFile(indexFile);
      } else {
        res.status(404).send('Build output not found.');
      }
    });
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`VirtuFit server running at http://localhost:${PORT}`);
  });
}

startServer();
