import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const fallback = [
  { textScore: 0.2, imageScore: 0.8 },
  { textScore: 0.5, imageScore: 0.3 },
  { textScore: 0.7, imageScore: 0.6 },
  { textScore: 0.1, imageScore: 0.9 },
  { textScore: 0.8, imageScore: 0.2 },
];

export default function DiscrepancyScatter({ data }) {
  const chartData = data ?? fallback;

  return (
    <div className="bg-white p-4 rounded shadow">
      <h3 className="text-lg font-semibold mb-4">Discrepancy Heatmap</h3>
      <ResponsiveContainer width="100%" height={200}>
        <ScatterChart data={chartData}>
          <CartesianGrid />
          <XAxis type="number" dataKey="textScore" name="Text Score" />
          <YAxis type="number" dataKey="imageScore" name="Image Score" />
          <Tooltip cursor={{ strokeDasharray: '3 3' }} />
          <Scatter name="Discrepancy" data={chartData} fill="#8884d8" />
        </ScatterChart>
      </ResponsiveContainer>
    </div>
  );
}