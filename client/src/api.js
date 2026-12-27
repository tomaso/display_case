export function apiUrl(path) {
  const base = process.env.REACT_APP_API_URL || '';
  return base.replace(/\/+$/, '') + path;
}
