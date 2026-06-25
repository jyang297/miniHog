const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export type TrendPoint = {
  date: string;
  count: number;
};

export type TrendsResponse = {
  project_id: string;
  event: string;
  points: TrendPoint[];
};

export async function captureEvent(event: string): Promise<void> {
  const response = await fetch(`${API_BASE_URL}/capture`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      project_id: "demo",
      event,
      distinct_id: "demo-user",
      properties: {
        source: "web"
      }
    })
  });

  if (!response.ok) {
    throw new Error(`Capture failed with ${response.status}`);
  }
}

export async function fetchTrends(event: string): Promise<TrendsResponse> {
  const params = new URLSearchParams({ event });
  const response = await fetch(
    `${API_BASE_URL}/api/projects/demo/insights/trends?${params.toString()}`
  );

  if (!response.ok) {
    throw new Error(`Trends query failed with ${response.status}`);
  }

  return response.json();
}
