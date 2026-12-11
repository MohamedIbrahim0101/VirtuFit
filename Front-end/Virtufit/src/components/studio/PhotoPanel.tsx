const buttonRow = {display: 'flex', gap: 8, flexWrap: 'wrap'} as const;
const growFill = {flex: 1} as const;

/** Left column of the studio: choose how to add a photo. */
export default function PhotoPanel() {
  return (
    <aside className="card studio-panel" aria-label="Your photo">
      <h2 className="panel-title">Your photo</h2>

      <div className="source-tabs" role="tablist" aria-label="Photo input method">
        <button type="button" className="source-tab active" role="tab" aria-selected="true" data-source-tab="upload">
          Upload
        </button>
        <button type="button" className="source-tab" role="tab" aria-selected="false" data-source-tab="qr">
          Phone QR
        </button>
      </div>

      {/* Upload */}
      <div id="pane-upload" className="source-pane active">
        <label id="upload-dropzone" className="upload-dropzone" htmlFor="file-upload-input">
          <strong style={{fontSize: '0.9375rem'}}>Upload a photo</strong>
          <span className="status-note">Drop a photo here, or browse for a JPEG, PNG or WebP.</span>
          <span className="btn btn-secondary btn-sm">Choose file</span>
        </label>
        <input id="file-upload-input" type="file" accept="image/*" className="sr-only" />
        <div id="upload-error" className="error-note" role="alert" />
      </div>

      <div className="form-group" style={{marginTop: 16}}>
        <label htmlFor="clothing-file-input" className="form-label">Clothing image for AI try-on</label>
        <input id="clothing-file-input" type="file" accept="image/jpeg,image/png,image/webp" className="input-field" />
        <img id="clothing-preview" className="try-on-clothing-preview" alt="Selected clothing image preview" hidden />
        <p id="clothing-file-name" className="status-note" aria-live="polite">Choose a JPEG, PNG or WebP image (up to 15 MB).</p>
        <div id="clothing-error" className="error-note" role="alert" />
      </div>

      {/* Phone QR */}
      <div id="pane-qr" className="source-pane">
        <p className="status-note">Scan this code with your phone, then take or pick a photo and it will show up here.</p>
        <div id="qr-container" className="qr-box" aria-label="QR code for mobile photo upload" />
        <p id="qr-status" className="status-note" aria-live="polite">
          Waiting for photo from phone…
        </p>
        <div style={buttonRow}>
          <button type="button" id="btn-refresh-qr" className="btn btn-secondary btn-sm" style={growFill}>
            New QR session
          </button>
          <a id="qr-mobile-link" href="#m-pending" target="_blank" rel="noopener" className="btn btn-ghost btn-sm" style={growFill}>
            Open phone link
          </a>
        </div>
        <div id="qr-error" className="error-note" role="alert" />
      </div>

      <div style={{borderTop: '1px solid var(--border)', paddingTop: 14, display: 'flex', flexDirection: 'column', gap: 8}}>
        <span className="status-note">Just want to try it out?</span>
        <button type="button" id="btn-load-sample" className="btn btn-secondary btn-sm">
          Load a sample photo
        </button>
      </div>
    </aside>
  );
}
