export default function PreviousSearches({ history = [], selected, onSelect }) {
  const runs = Array.isArray(history) ? history : [];

  return (
    <div className="bg-white rounded-xl border border-gray-100 p-5">
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-semibold text-gray-800">Previous Searches</h3>
      </div>
      {runs.length === 0 ? (
        <p className="text-sm text-gray-600">No previous searches yet. Run the agent to populate history.</p>
      ) : (
        <div className="space-y-3">
          {runs.map((run, index) => {
            const isSelected = selected?.category === run.category && selected?.completed_at === run.completed_at;
            return (
              <button
                key={`${run.category}-${run.completed_at}-${index}`}
                onClick={() => onSelect(run)}
                className={`w-full text-left rounded-lg border px-4 py-3 transition ${isSelected ? "border-slate-900 bg-slate-50" : "border-gray-200 bg-white hover:border-gray-300"}`}
              >
                <div className="text-sm font-medium text-gray-900">{run.category}</div>
                <div className="text-xs text-gray-500 mt-1">
                  {new Date(run.completed_at).toLocaleString()} • {run.products_collected} products
                </div>
                <div className="text-xs text-gray-500 mt-1">Trigger: {run.triggered_by}</div>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}
