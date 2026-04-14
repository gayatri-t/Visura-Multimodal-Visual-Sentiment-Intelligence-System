import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';

export default function CategoryPerformance({ data, highlight, category }) {
  const chartData = data ? Object.entries(data).map(([categoryName, metrics]) => ({
    category: categoryName.replace(' ', '\n'),
    rawCategory: categoryName,
    mae: metrics.mae
  })) : [];

  return (
    <div className="bg-white p-4 rounded shadow">
      <h3 className="text-lg font-semibold mb-4">
        Category Performance{category ? ` — ${category}` : ''}
      </h3>
      <ResponsiveContainer width="100%" height={200}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="category" />
          <YAxis />
          <Tooltip formatter={(value) => [value.toFixed(3), 'MAE']} />
          <Bar dataKey="mae" fill="#8884d8" isAnimationActive={false}>
            {chartData.map((entry) => (
              <Cell
                key={entry.rawCategory}
                fill={entry.rawCategory.toLowerCase() === highlight?.toLowerCase() ? '#2563eb' : '#8884d8'}
              />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}