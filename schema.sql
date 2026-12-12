create table if not exists public.inquiries (id bigint generated always as identity primary key, question text not null check(length(question)<=2000), answer text, created_at timestamptz default now());
alter table public.inquiries enable row level security;
-- Use server-only service_role key. Never expose it in browser or GitHub.
