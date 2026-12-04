import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
};

function contained(root, candidate) {
  const relative = path.relative(root, candidate);
  return relative === '' || (!relative.startsWith(`..${path.sep}`) && relative !== '..' && !path.isAbsolute(relative));
}

function sendFile(res, file, status) {
  const body = fs.readFileSync(file);
  res.writeHead(status, {
    'Content-Type': TYPES[path.extname(file).toLowerCase()] ?? 'application/octet-stream',
    'Content-Length': body.length,
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
  });
  res.end(body);
}

function sendText(res, status, body) {
  const data = Buffer.from(body);
  res.writeHead(status, {
    'Content-Type': 'text/plain; charset=utf-8',
    'Content-Length': data.length,
    'Cache-Control': 'no-store',
  });
  res.end(data);
}

function sendNotFound(res, root) {
  const notFound = path.join(root, '404.html');
  if (fs.existsSync(notFound) && fs.statSync(notFound).isFile() && contained(root, notFound)) {
    sendFile(res, notFound, 404);
    return;
  }
  sendText(res, 404, 'not found');
}

function serve(root, req, res) {
  let pathname = '/';
  try {
    pathname = decodeURIComponent(new URL(req.url ?? '/', 'http://127.0.0.1').pathname);
  } catch {
    sendText(res, 400, 'bad request');
    return;
  }

  const candidate = path.resolve(root, pathname.replace(/^\/+/, ''));
  if (!contained(root, candidate)) {
    sendNotFound(res, root);
    return;
  }

  let realRoot = root;
  try {
    realRoot = fs.realpathSync(root);
  } catch {
    sendText(res, 500, 'internal error');
    return;
  }

  if (!fs.existsSync(candidate)) {
    sendNotFound(res, realRoot);
    return;
  }

  let realCandidate;
  try {
    realCandidate = fs.realpathSync(candidate);
  } catch {
    sendNotFound(res, realRoot);
    return;
  }
  if (!contained(realRoot, realCandidate)) {
    sendNotFound(res, realRoot);
    return;
  }

  const stat = fs.statSync(realCandidate);
  if (stat.isDirectory()) {
    if (!pathname.endsWith('/')) {
      res.writeHead(308, { Location: `${pathname}/`, 'Cache-Control': 'no-store' });
      res.end();
      return;
    }
    const indexPath = path.join(realCandidate, 'index.html');
    if (fs.existsSync(indexPath) && contained(realRoot, fs.realpathSync(indexPath))) {
      sendFile(res, indexPath, 200);
      return;
    }
    sendNotFound(res, realRoot);
    return;
  }

  if (stat.isFile()) {
    sendFile(res, realCandidate, 200);
    return;
  }
  sendNotFound(res, realRoot);
}

export function createStaticApp(rootDir) {
  const root = path.resolve(rootDir);
  if (!fs.existsSync(root) || !fs.statSync(root).isDirectory()) {
    throw new Error(`静态目录不存在: ${rootDir}`);
  }
  const server = http.createServer((req, res) => {
    try {
      serve(root, req, res);
    } catch (error) {
      console.error(error instanceof Error ? error.message : error);
      if (!res.headersSent) sendText(res, 500, 'internal error');
      else res.end();
    }
  });

  return {
    listen(port = 0) {
      return new Promise((resolve, reject) => {
        const onError = (error) => {
          server.off('error', onError);
          reject(error);
        };
        server.on('error', onError);
        server.listen(port, '127.0.0.1', () => {
          server.off('error', onError);
          const address = server.address();
          if (!address || typeof address === 'string') {
            reject(new Error('无法确定监听端口'));
            return;
          }
          resolve(address.port);
        });
      });
    },
    close() {
      return new Promise((resolve, reject) => {
        server.close((error) => (error ? reject(error) : resolve()));
      });
    },
  };
}

function isDirectRun() {
  if (!process.argv[1]) return false;
  return fs.realpathSync(process.argv[1]) === fs.realpathSync(fileURLToPath(import.meta.url));
}

if (isDirectRun()) {
  const requested = process.argv[2];
  if (!requested) {
    console.error('用法: node tests/static-server.mjs <dist 或 dist-preview>');
    process.exit(1);
  }
  const portValue = process.env.PORT ?? '4321';
  const port = Number(portValue);
  if (!Number.isInteger(port) || port < 0 || port > 65535) {
    console.error(`无效端口: ${portValue}`);
    process.exit(1);
  }
  const app = createStaticApp(requested);
  app.listen(port).then((actual) => {
    console.log(`http://127.0.0.1:${actual}`);
  }).catch((error) => {
    console.error(error instanceof Error ? error.message : error);
    process.exit(1);
  });
}
