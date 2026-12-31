// 12.5 -> ₹12.50
export function inr(amount) {
  return "₹" + Number(amount || 0).toFixed(2);
}

// the API sends UTC times, this shows them in the user's local time
export function formatDate(value) {
  return value ? new Date(value).toLocaleString() : "-";
}
