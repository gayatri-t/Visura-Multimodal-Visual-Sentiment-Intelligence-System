/**
 * Agent Activity Feed
 * Shows current agent state + last collection run details.
 * "Trigger Collection" button manually fires an agent run.
 */
import { triggerAgent } from "../lib/api";

export default function AgentActivityFeed({ status }) {
  const handleTrigger = async () => {
    if (!status?.low_confidence_categories?.length) return;
    const cat = status.low_confidence_categories[0];
    await triggerAgent(cat);
  };

  return (
    <div className="bg-white rounded-xl border border-gray-100 p-5">
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-semibold text-gray-800">Agent Activity</h3>
        <span className={`text-xs px-2 py-1 rounded-full font-medium ${
          status?.state === "IDLE" ? "bg-gray-100 text-gray-600" : "bg-blue-100 text-blue-700"
        }`}>
          {status?.state ?? "—"}
        </span>
      </div>
      {status?.last_run && (
        <div className="text-sm text-gray-600 space-y-1">
          <p><span className="font-medium">Last run:</span> {status.last_run.category}</p>
          <p><span className="font-medium">Collected:</span> {status.last_run.products_collected} products</p>
          <p><span className="font-medium">Trigger:</span> {status.last_run.triggered_by}</p>
        </div>
      )}
      {status?.low_confidence_categories?.length > 0 && (
        <div className="mt-4">
          <p className="text-xs text-gray-500 mb-2">Low-confidence categories:</p>
          <div className="flex flex-wrap gap-2">
            {status.low_confidence_categories.map(cat => (
              <span key={cat} className="text-xs bg-red-50 text-red-600 px-2 py-1 rounded-full">
                {cat}
              </span>
            ))}
          </div>
          <button
            onClick={handleTrigger}
            className="mt-3 w-full text-sm bg-gray-900 text-white py-2 rounded-lg hover:bg-gray-700 transition"
          >
            Trigger Collection
          </button>
        </div>
      )}
    </div>
  );
}
