import { fireEvent, render, screen } from '@testing-library/react';
import App from './App';

const originalFetch = global.fetch;
const originalEnv = process.env;

beforeEach(() => {
  global.fetch = jest.fn().mockResolvedValue({ json: () => null });
  process.env = { ...originalEnv };
  delete process.env.REACT_APP_API_URL;
});

afterEach(() => {
  global.fetch = originalFetch;
  process.env = originalEnv;
});

test('sends startup commands to the serving instance by default', () => {
  render(<App />);
  expect(fetch.mock.calls.map(([url]) => url)).toEqual([
    '/trains/dcc/power/1',
    '/trains/dcc/5/8/1',
  ]);
});

test('uses the configured API base for startup and lighting controls', () => {
  process.env.REACT_APP_API_URL = 'http://localhost:8001/api/';
  render(<App />);
  fireEvent.click(screen.getAllByLabelText('light')[0]);
  fireEvent.click(screen.getAllByLabelText('switch lights')[0]);
  expect(fetch.mock.calls.map(([url]) => url)).toEqual([
    'http://localhost:8001/api/trains/dcc/power/1',
    'http://localhost:8001/api/trains/dcc/5/8/1',
    'http://localhost:8001/api/neopixel/all/255',
    'http://localhost:8001/api/trains/light/2/255',
  ]);
});
