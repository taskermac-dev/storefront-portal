import { formatPrice, formatQuantity } from './format';

test('formats USD', () => {
  expect(formatPrice(10, 'USD')).toBe('$10.00');
});

test('formats other currencies', () => {
  expect(formatPrice(10, 'EUR')).toBe('10.00 EUR');
});

test('formats singular quantity', () => {
  expect(formatQuantity(1, 'item')).toBe('1 item');
});

test('formats plural quantity', () => {
  expect(formatQuantity(3, 'item')).toBe('3 items');
});
