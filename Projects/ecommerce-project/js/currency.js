export const USD_TO_INR = 90;

const inrFormatter = new Intl.NumberFormat("en-IN", {
  style: "currency",
  currency: "INR",
  minimumFractionDigits: 2,
  maximumFractionDigits: 2
});

export const formatINR = (usdAmount) => inrFormatter.format(Number(usdAmount) * USD_TO_INR);
