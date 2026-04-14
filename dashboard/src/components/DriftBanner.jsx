/**
 * Drift Warning Banner
 * Shown at the top of Overview when Evidently detects feature drift.
 * Links to the detailed drift report page.
 */
export default function DriftBanner({ drift = [] }) {
  const item = drift[0];
  const message = item
    ? `${item.feature} distribution has shifted for "${item.category}". ${item.message}`
    : 'A drift signal was detected in the latest model performance metrics.';

  return (
    <div className="bg-amber-50 border border-amber-200 rounded-lg px-4 py-3 flex items-center gap-3">
      <span className="text-amber-500 text-lg">⚠</span>
      <div>
        <p className="font-medium text-amber-800 text-sm">Data drift detected</p>
        <p className="text-amber-600 text-xs">{message}</p>
      </div>
    </div>
  );
}
