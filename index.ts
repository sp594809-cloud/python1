// Supabase Edge Function: hourly 7-day content retention sweep.
// Runs sweep_expired_content() which is defined in schema.sql.
// Schedule in supabase/config.toml:
//   [functions.cleanup]
//   schedule = "0 * * * *"
//
// Free tier: 500k invocations/mo, well within budget.

import { createClient } from 'jsr:@supabase/supabase-js@2';

Deno.serve(async () => {
  const url = Deno.env.get('SUPABASE_URL');
  const key = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY');
  if (!url || !key) {
    return new Response('Missing SUPABASE_URL or SUPABASE_SERVICE_ROLE_KEY', { status: 500 });
  }

  // Service role bypasses RLS so the sweep can see every row.
  const admin = createClient(url, key, {
    auth: { persistSession: false, autoRefreshToken: false },
  });

  const { data, error } = await admin.rpc('sweep_expired_content');
  if (error) {
    console.error('sweep_expired_content failed:', error.message);
    return new Response(error.message, { status: 500 });
  }

  return new Response(JSON.stringify(data), {
    status: 200,
    headers: { 'content-type': 'application/json' },
  });
});
