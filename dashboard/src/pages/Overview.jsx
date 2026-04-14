/**
 * Overview Dashboard — main landing page.
 *
 * Panels:
 *   1. Risk Distribution     — donut chart: low / medium / high risk products
 *   2. Discrepancy Heatmap   — text vs image discrepancy scores scatter
 *   3. Category Performance  — bar chart: MAE per category
 *   4. Agent Activity Feed   — live agent state + last collection run
 *   5. Failure Case Explorer — products with highest prediction error
 */
import { useEffect, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import RiskDistribution from "../components/RiskDistribution";
import DiscrepancyScatter from "../components/DiscrepancyScatter";
import CategoryPerformance from "../components/CategoryPerformance";
import AgentActivityFeed from "../components/AgentActivityFeed";
import FailureCaseTable from "../components/FailureCaseTable";
import DriftBanner from "../components/DriftBanner";
import PreviousSearches from "../components/PreviousSearches";
import SearchDetails from "../components/SearchDetails";
import { fetchMetrics, fetchAgentStatus } from "../lib/api";

export default function Overview() {
  const [selectedSearch, setSelectedSearch] = useState(null);
  const { data: agentStatus } = useQuery({ queryKey: ["agent"], queryFn: fetchAgentStatus, refetchInterval: 5000 });

  useEffect(() => {
    if (!selectedSearch && agentStatus) {
      setSelectedSearch(agentStatus.history?.[0] ?? agentStatus.last_run ?? null);
    }
  }, [agentStatus, selectedSearch]);

  const { data: metrics } = useQuery({
    queryKey: ["metrics", selectedSearch?.category],
    queryFn: () => fetchMetrics(selectedSearch?.category),
    enabled: !!selectedSearch,
    refetchInterval: 5000,
  });

  return (
    <div className="p-6 space-y-6">
      {metrics?.drift_status === "WARNING" && <DriftBanner drift={metrics.drift_details} />}
      <div className="grid grid-cols-4 gap-6">
        <PreviousSearches
          history={agentStatus?.history}
          selected={selectedSearch}
          onSelect={setSelectedSearch}
        />
        <div className="col-span-3 space-y-6">
          <SearchDetails run={selectedSearch} />
          <div className="grid grid-cols-3 gap-6">
            <RiskDistribution data={metrics} />
            <DiscrepancyScatter data={metrics?.discrepancy_scatter} />
            <CategoryPerformance
              data={metrics?.by_category}
              highlight={selectedSearch?.category}
              category={selectedSearch?.category}
            />
          </div>
          <div className="grid grid-cols-2 gap-6">
            <AgentActivityFeed status={agentStatus} />
            <FailureCaseTable cases={metrics?.failure_cases} category={selectedSearch?.category} />
          </div>
        </div>
      </div>
    </div>
  );
}
