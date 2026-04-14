export default function SearchDetails({ run }) {
  if (!run) {
    return (
      <div className="bg-white rounded-xl border border-gray-100 p-5">
        <h3 className="font-semibold text-gray-800 mb-2">Search Details</h3>
        <p className="text-sm text-gray-600">Select a previous search to view the category, collection count, and run metadata.</p>
      </div>
    );
  }

  return (
    <div className="bg-white rounded-xl border border-gray-100 p-5">
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-semibold text-gray-800">Search Details</h3>
        <span className="text-xs bg-slate-100 text-slate-700 px-2 py-1 rounded-full">Selected</span>
      </div>
      <div className="grid grid-cols-2 gap-4 text-sm text-gray-700">
        <div>
          <div className="font-medium text-gray-900">Category</div>
          <div>{run.category}</div>
        </div>
        <div>
          <div className="font-medium text-gray-900">Collected</div>
          <div>{run.products_collected} products</div>
        </div>
        <div>
          <div className="font-medium text-gray-900">Trigger</div>
          <div>{run.triggered_by}</div>
        </div>
        <div>
          <div className="font-medium text-gray-900">Completed</div>
          <div>{new Date(run.completed_at).toLocaleString()}</div>
        </div>
      </div>
    </div>
  );
}
