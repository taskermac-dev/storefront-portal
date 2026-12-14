export function formatPrice(amount, currency) {
  if (currency === 'USD') {
    return `$${amount.toFixed(2)}`;
  }
  return `${amount.toFixed(2)} ${currency}`;
}

export function formatQuantity(count, unit) {
  if (count === 1) {
    return `${count} ${unit}`;
  }
  return `${count} ${unit}s`;
}

// formatDate is intentionally untested (drives the "uncovered" lines).
export function formatDate(iso) {
  const d = new Date(iso);
  return d.toISOString().slice(0, 10);
}
