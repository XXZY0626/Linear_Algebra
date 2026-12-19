'use strict';

const obsidian = require('obsidian');
const http = require('http');
const fs = require('fs');
const path = require('path');

/**
 * Embed local HTML in reading view.
 *
 * Plotly 3D WebGL often paints a blank #plot inside sandboxed app:// iframes.
 * Serve the vault over 127.0.0.1 and point the iframe at http:// — same path the
 * system browser uses successfully — so relative vendor/plotly-*.js + WebGL work.
 */
class HtmlEmbedPlugin extends obsidian.Plugin {
  async onload() {
    this.server = null;
    this.serverPort = 0;
    this.serverBase = '';
    console.log('HTML Embed plugin loaded 1.0.3 (loopback http for WebGL)');

    try {
      await this.ensureServer();
    } catch (err) {
      console.error('html-embed: loopback server failed', err);
    }

    this.registerMarkdownCodeBlockProcessor('html-embed', (source, el, ctx) => {
      void this.renderEmbed(source, el);
    });
  }

  onunload() {
    this.stopServer();
    console.log('HTML Embed plugin unloaded');
  }

  stopServer() {
    if (this.server) {
      try {
        this.server.close();
      } catch (_) {
        /* ignore */
      }
      this.server = null;
      this.serverPort = 0;
      this.serverBase = '';
    }
  }

  async ensureServer() {
    if (this.server && this.serverPort) {
      return this.serverPort;
    }

    const vaultPath = this.app.vault.adapter.basePath;
    if (!vaultPath) {
      throw new Error('vault basePath unavailable');
    }
    const root = path.resolve(vaultPath);

    const mime = {
      '.html': 'text/html; charset=utf-8',
      '.htm': 'text/html; charset=utf-8',
      '.js': 'application/javascript; charset=utf-8',
      '.mjs': 'application/javascript; charset=utf-8',
      '.css': 'text/css; charset=utf-8',
      '.json': 'application/json; charset=utf-8',
      '.png': 'image/png',
      '.jpg': 'image/jpeg',
      '.jpeg': 'image/jpeg',
      '.gif': 'image/gif',
      '.svg': 'image/svg+xml',
      '.wasm': 'application/wasm',
      '.map': 'application/json',
    };

    this.server = http.createServer((req, res) => {
      try {
        const rawUrl = (req.url || '/').split('?')[0];
        let rel = decodeURIComponent(rawUrl).replace(/^\/+/, '');
        rel = rel.replace(/\\/g, '/');
        if (!rel || rel.includes('..')) {
          res.writeHead(400);
          res.end('bad path');
          return;
        }
        const abs = path.resolve(root, rel);
        if (abs !== root && !abs.startsWith(root + path.sep)) {
          res.writeHead(403);
          res.end('forbidden');
          return;
        }
        if (!fs.existsSync(abs) || fs.statSync(abs).isDirectory()) {
          res.writeHead(404);
          res.end('not found');
          return;
        }
        const ext = path.extname(abs).toLowerCase();
        res.writeHead(200, {
          'Content-Type': mime[ext] || 'application/octet-stream',
          'Cache-Control': 'no-cache',
          'Access-Control-Allow-Origin': '*',
        });
        fs.createReadStream(abs).pipe(res);
      } catch (err) {
        res.writeHead(500);
        res.end(String(err && err.message ? err.message : err));
      }
    });

    await new Promise((resolve, reject) => {
      const onErr = (err) => {
        this.server = null;
        reject(err);
      };
      this.server.once('error', onErr);
      this.server.listen(0, '127.0.0.1', () => {
        this.server.removeListener('error', onErr);
        const addr = this.server.address();
        this.serverPort = addr && addr.port ? addr.port : 0;
        this.serverBase = `http://127.0.0.1:${this.serverPort}`;
        console.log('html-embed: loopback', this.serverBase, '→', root);
        resolve(this.serverPort);
      });
    });

    return this.serverPort;
  }

  async renderEmbed(source, el) {
    const lines = source.trim().split('\n').map((l) => l.trim()).filter(Boolean);
    let filePath = '';
    let height = '600';
    let width = '100%';

    for (const line of lines) {
      const [key, ...rest] = line.split(':');
      const value = rest.join(':').trim();
      if (!value) {
        filePath = line;
      } else if (key.trim().toLowerCase() === 'file') {
        filePath = value;
      } else if (key.trim().toLowerCase() === 'height') {
        height = value;
      } else if (key.trim().toLowerCase() === 'width') {
        width = value;
      }
    }

    if (!filePath) {
      el.createEl('div', {
        text: 'html-embed: missing "file:" path',
        attr: {
          style:
            'color:#d94c4c;font-family:monospace;padding:8px;border:1px solid #d94c4c;border-radius:4px',
        },
      });
      return;
    }

    const normalize = filePath.replace(/\\/g, '/').replace(/^\.\//, '');
    let vaultPath = '';
    try {
      vaultPath = this.app.vault.adapter.basePath || '';
    } catch (_) {
      vaultPath = '';
    }
    const resolvedPath = (vaultPath ? vaultPath.replace(/\\/g, '/') + '/' : '') + normalize;
    const fileUrl = 'file:///' + encodeURI(resolvedPath).replace(/#/g, '%23');

    const frameStyle =
      `border:1px solid var(--background-modifier-border);border-radius:6px;` +
      `background:var(--background-primary);width:${width};height:${height}px;`;

    let embedSrc = '';
    try {
      await this.ensureServer();
      embedSrc = `${this.serverBase}/${normalize.split('/').map(encodeURIComponent).join('/')}`;
    } catch (err) {
      console.warn('html-embed: using resource URL fallback', err);
    }

    if (!embedSrc) {
      try {
        if (this.app.vault.adapter.getResourcePath) {
          embedSrc = this.app.vault.adapter.getResourcePath(normalize);
        }
      } catch (err) {
        console.error('html-embed: getResourcePath failed', normalize, err);
      }
    }

    if (!embedSrc) {
      el.createEl('div', {
        text: 'html-embed: cannot resolve ' + normalize,
        attr: {
          style:
            'color:#d94c4c;font-family:monospace;padding:8px;border:1px solid #d94c4c;border-radius:4px',
        },
      });
      return;
    }

    const iframe = el.createEl('iframe', {
      attr: {
        src: embedSrc,
        width: width,
        height: height,
        style: frameStyle,
        // http://127.0.0.1 needs scripts; same-origin so Plotly can resize.
        sandbox: 'allow-scripts allow-same-origin allow-forms allow-popups',
      },
    });
    this.hookResize(iframe);

    const link = el.createEl('div', {
      attr: {
        style:
          'font-size:11px;color:var(--text-muted);margin-top:4px;text-align:right',
      },
    });
    link.createEl('a', {
      text: 'Open ' + filePath + ' in browser ↗',
      attr: { href: fileUrl, target: '_blank' },
    });
  }

  hookResize(iframe) {
    iframe.addEventListener('load', () => {
      try {
        const win = iframe.contentWindow;
        if (!win) return;
        const fire = () => {
          try {
            win.dispatchEvent(new Event('resize'));
            if (win.Plotly && win.Plotly.Plots && typeof win.Plotly.Plots.resize === 'function') {
              const plot = win.document.getElementById('plot');
              if (plot) win.Plotly.Plots.resize(plot);
            }
          } catch (_) {
            /* ignore */
          }
        };
        fire();
        win.setTimeout(fire, 80);
        win.setTimeout(fire, 300);
      } catch (_) {
        /* ignore */
      }
    });
  }
}

module.exports = HtmlEmbedPlugin;
