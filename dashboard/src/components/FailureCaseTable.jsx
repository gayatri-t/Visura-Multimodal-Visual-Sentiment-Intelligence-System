export default function FailureCaseTable({ cases, category }) {
  const defaultCases = [
    { product: 'Summer Dress A', predicted: 0.15, actual: 0.85, error: 0.7 },
    { product: 'Summer Dress B', predicted: 0.20, actual: 0.90, error: 0.7 },
    { product: 'Bohemian Sandals C', predicted: 0.25, actual: 0.95, error: 0.7 },
  ];
  const rows = cases ?? defaultCases;
  const title = category ? `Failure Case Explorer — ${category}` : 'Failure Case Explorer';

  return (
    <div className="bg-white p-4 rounded shadow">
      <h3 className="text-lg font-semibold mb-4">{title}</h3>
      <table className="w-full text-sm">
        <thead>
          <tr className="border-b">
            <th className="text-left py-2">Product</th>
            <th className="text-right py-2">Predicted</th>
            <th className="text-right py-2">Actual</th>
            <th className="text-right py-2">Error</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row, index) => (
            <tr key={index} className="border-b">
              <td className="py-2">{row.product}</td>
              <td className="text-right py-2">{row.predicted.toFixed(2)}</td>
              <td className="text-right py-2">{row.actual.toFixed(2)}</td>
              <td className="text-right py-2">{row.error.toFixed(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}