import React from 'react';
import { renderToString } from 'react-dom/server';
import App from './App';

test('renders welcome heading', () => {
  const html = renderToString(<App />);
  expect(html).toContain('Welcome');
});
