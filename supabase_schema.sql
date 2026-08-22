-- ============================================================================
-- 🐍 Python Mastery Course — Supabase Schema
-- Paste this entire file into the Supabase SQL Editor and click RUN.
-- It creates the tables needed for student login + progress tracking.
-- ============================================================================

-- 1. STUDENTS table
create table if not exists public.students (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  enrollment_no text not null unique,
  created_at timestamptz not null default now(),
  last_seen_at timestamptz default now()
);

create index if not exists students_enrollment_idx on public.students (enrollment_no);

-- 2. LESSON_PROGRESS table
-- Each row = one lesson completed by one student
create table if not exists public.lesson_progress (
  id bigserial primary key,
  student_id uuid not null references public.students(id) on delete cascade,
  module_id text not null,
  lesson_id text not null,
  completed_at timestamptz not null default now(),
  unique (student_id, module_id, lesson_id)
);

create index if not exists lesson_progress_student_idx on public.lesson_progress (student_id);
create index if not exists lesson_progress_module_idx on public.lesson_progress (module_id);

-- 3. UPDATE last_seen_at on every new login (optional trigger)
create or replace function public.touch_last_seen()
returns trigger as $$
begin
  update public.students
  set last_seen_at = now()
  where id = new.id;
  return new;
end;
$$ language plpgsql;

drop trigger if exists trg_touch_last_seen on public.students;
create trigger trg_touch_last_seen
  after update on public.students
  for each row execute function public.touch_last_seen();

-- 4. ROW LEVEL SECURITY (open for anon key — fine for this simple use case)
alter table public.students enable row level security;
alter table public.lesson_progress enable row level security;

drop policy if exists "anon_all_students" on public.students;
create policy "anon_all_students" on public.students
  for all using (true) with check (true);

drop policy if exists "anon_all_progress" on public.lesson_progress;
create policy "anon_all_progress" on public.lesson_progress
  for all using (true) with check (true);

-- Done. Verify by running:
--   select * from public.students;
--   select * from public.lesson_progress;
