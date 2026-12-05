export async function onRequestGet(context) {
  const url = new URL(context.request.url);
  const slug = (url.searchParams.get("slug") || "").trim().toLowerCase();
  const assetRes = await context.env.ASSETS.fetch(new URL("/api/changes.json", url.origin));
  if (!assetRes.ok) {
    return new Response(JSON.stringify({ error: "Ledger JSON unavailable" }), {
      status: 500,
      headers: { "Content-Type": "application/json; charset=utf-8" },
    });
  }
  const data = await assetRes.json();
  const changes = Array.isArray(data.changes) ? data.changes : [];
  const filtered = slug ? changes.filter((c) => (c.slug || "").toLowerCase() === slug) : changes;
  return new Response(
    JSON.stringify({ slug: slug || null, count: filtered.length, changes: filtered }, null, 2),
    {
      status: slug && filtered.length === 0 ? 404 : 200,
      headers: {
        "Content-Type": "application/json; charset=utf-8",
        "Access-Control-Allow-Origin": "*",
        "Cache-Control": "public, max-age=300",
      },
    }
  );
}
