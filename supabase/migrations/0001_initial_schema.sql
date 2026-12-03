-- Vakeel-Yar initial schema
-- Apply with Supabase CLI: supabase db push
-- Legal source text is versioned; do not overwrite historical source text.

create extension if not exists pgcrypto;

create table if not exists public.legal_documents (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  document_type text not null default 'law',
  jurisdiction text not null default 'IR',
  official_number text,
  adopted_at date,
  effective_from date,
  effective_until date,
  status text not null default 'draft' check (status in ('draft','published','historical','repealed')),
  visibility text not null default 'public' check (visibility in ('public','private')),
  owner_id uuid references auth.users(id) on delete set null,
  summary text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check (effective_until is null or effective_from is null or effective_until >= effective_from)
);

create table if not exists public.document_versions (
  id uuid primary key default gen_random_uuid(),
  document_id uuid not null references public.legal_documents(id) on delete cascade,
  version_label text not null,
  source_text text not null,
  source_url text,
  source_publisher text,
  published_at date,
  retrieved_at timestamptz not null default now(),
  checksum text generated always as (encode(digest(source_text, 'sha256'), 'hex')) stored,
  is_official_source boolean not null default false,
  change_note text,
  created_by uuid references auth.users(id) on delete set null,
  created_at timestamptz not null default now(),
  unique(document_id, version_label)
);

create table if not exists public.legal_articles (
  id uuid primary key default gen_random_uuid(),
  document_id uuid not null references public.legal_documents(id) on delete cascade,
  version_id uuid references public.document_versions(id) on delete set null,
  article_number text not null,
  heading text,
  body_text text not null,
  notes text,
  sort_order integer not null default 0,
  created_at timestamptz not null default now(),
  unique(document_id, version_id, article_number)
);

create table if not exists public.legal_sources (
  id uuid primary key default gen_random_uuid(),
  document_id uuid references public.legal_documents(id) on delete cascade,
  title text not null,
  publisher text,
  source_url text not null,
  source_kind text not null default 'official',
  accessed_at timestamptz not null default now(),
  reliability_note text,
  created_at timestamptz not null default now()
);

create table if not exists public.amendments (
  id uuid primary key default gen_random_uuid(),
  document_id uuid not null references public.legal_documents(id) on delete cascade,
  amendment_title text not null,
  amendment_date date,
  affected_provision text,
  amendment_text text not null,
  source_id uuid references public.legal_sources(id) on delete set null,
  effective_from date,
  created_at timestamptz not null default now()
);

create table if not exists public.judicial_decisions (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  decision_number text,
  decision_date date,
  court_name text,
  decision_type text not null default 'other',
  subject_tags text[] not null default '{}',
  full_text text,
  source_id uuid references public.legal_sources(id) on delete set null,
  status text not null default 'unverified' check (status in ('unverified','verified','historical')),
  created_at timestamptz not null default now()
);

create table if not exists public.citations (
  id uuid primary key default gen_random_uuid(),
  from_document_id uuid references public.legal_documents(id) on delete cascade,
  from_article_id uuid references public.legal_articles(id) on delete cascade,
  to_document_id uuid references public.legal_documents(id) on delete cascade,
  to_article_id uuid references public.legal_articles(id) on delete cascade,
  decision_id uuid references public.judicial_decisions(id) on delete cascade,
  citation_text text not null,
  relation_type text not null default 'references',
  created_at timestamptz not null default now(),
  check (from_document_id is not null or from_article_id is not null or decision_id is not null),
  check (to_document_id is not null or to_article_id is not null or decision_id is not null)
);

create table if not exists public.folders (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  name text not null,
  parent_id uuid references public.folders(id) on delete cascade,
  created_at timestamptz not null default now(),
  unique(user_id, parent_id, name)
);

create table if not exists public.research_notes (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  folder_id uuid references public.folders(id) on delete set null,
  title text not null,
  body text not null default '',
  linked_document_id uuid references public.legal_documents(id) on delete set null,
  linked_article_id uuid references public.legal_articles(id) on delete set null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.ingestion_jobs (
  id uuid primary key default gen_random_uuid(),
  requested_by uuid references auth.users(id) on delete set null,
  source_url text,
  source_title text,
  status text not null default 'queued' check (status in ('queued','running','completed','failed','needs_review')),
  error_message text,
  result_document_id uuid references public.legal_documents(id) on delete set null,
  created_at timestamptz not null default now(),
  completed_at timestamptz
);

create table if not exists public.review_events (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users(id) on delete set null,
  document_id uuid references public.legal_documents(id) on delete cascade,
  version_id uuid references public.document_versions(id) on delete cascade,
  article_id uuid references public.legal_articles(id) on delete cascade,
  review_status text not null check (review_status in ('unverified','verified','rejected','historical')),
  review_note text,
  created_at timestamptz not null default now()
);

create index if not exists idx_legal_documents_status on public.legal_documents(status, visibility);
create index if not exists idx_legal_documents_title on public.legal_documents using gin (to_tsvector('simple', title));
create index if not exists idx_document_versions_document on public.document_versions(document_id, created_at desc);
create index if not exists idx_legal_articles_document_sort on public.legal_articles(document_id, sort_order);
create index if not exists idx_legal_articles_search on public.legal_articles using gin (to_tsvector('simple', coalesce(heading,'') || ' ' || body_text));
create index if not exists idx_judicial_decisions_date on public.judicial_decisions(decision_date desc);
create index if not exists idx_research_notes_user on public.research_notes(user_id, updated_at desc);
create index if not exists idx_folders_user on public.folders(user_id);

create or replace function public.set_updated_at()
returns trigger language plpgsql as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists legal_documents_set_updated_at on public.legal_documents;
create trigger legal_documents_set_updated_at before update on public.legal_documents
for each row execute function public.set_updated_at();
drop trigger if exists research_notes_set_updated_at on public.research_notes;
create trigger research_notes_set_updated_at before update on public.research_notes
for each row execute function public.set_updated_at();

-- Preserve historical source snapshots: append a new version instead of editing one.
create or replace function public.prevent_version_mutation()
returns trigger language plpgsql as $$
begin
  raise exception 'Document versions are immutable; insert a new version instead.';
end;
$$;
drop trigger if exists document_versions_immutable on public.document_versions;
create trigger document_versions_immutable before update or delete on public.document_versions
for each row execute function public.prevent_version_mutation();

alter table public.legal_documents enable row level security;
alter table public.document_versions enable row level security;
alter table public.legal_articles enable row level security;
alter table public.legal_sources enable row level security;
alter table public.amendments enable row level security;
alter table public.judicial_decisions enable row level security;
alter table public.citations enable row level security;
alter table public.folders enable row level security;
alter table public.research_notes enable row level security;
alter table public.ingestion_jobs enable row level security;
alter table public.review_events enable row level security;

-- Public legal library is readable; private documents remain owner-only.
drop policy if exists "read public or owned legal documents" on public.legal_documents;
create policy "read public or owned legal documents" on public.legal_documents
for select to authenticated using ((visibility = 'public' and status in ('published','historical','repealed')) or owner_id = auth.uid());
drop policy if exists "owners insert legal documents" on public.legal_documents;
create policy "owners insert legal documents" on public.legal_documents
for insert to authenticated with check (owner_id = auth.uid());
drop policy if exists "owners update legal documents" on public.legal_documents;
create policy "owners update legal documents" on public.legal_documents
for update to authenticated using (owner_id = auth.uid()) with check (owner_id = auth.uid());
drop policy if exists "owners delete legal documents" on public.legal_documents;
create policy "owners delete legal documents" on public.legal_documents
for delete to authenticated using (owner_id = auth.uid());

drop policy if exists "read versions for readable documents" on public.document_versions;
create policy "read versions for readable documents" on public.document_versions
for select to authenticated using (exists (select 1 from public.legal_documents d where d.id = document_id and ((d.visibility='public' and d.status in ('published','historical','repealed')) or d.owner_id=auth.uid())));
drop policy if exists "owners add versions" on public.document_versions;
create policy "owners add versions" on public.document_versions
for insert to authenticated with check (created_by = auth.uid() and exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()));

drop policy if exists "read articles for readable documents" on public.legal_articles;
create policy "read articles for readable documents" on public.legal_articles
for select to authenticated using (exists (select 1 from public.legal_documents d where d.id=document_id and ((d.visibility='public' and d.status in ('published','historical','repealed')) or d.owner_id=auth.uid())));
drop policy if exists "owners manage articles" on public.legal_articles;
create policy "owners manage articles" on public.legal_articles
for all to authenticated using (exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()))
with check (exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()));

drop policy if exists "read sources for readable documents" on public.legal_sources;
create policy "read sources for readable documents" on public.legal_sources
for select to authenticated using (document_id is null or exists (select 1 from public.legal_documents d where d.id=document_id and ((d.visibility='public' and d.status in ('published','historical','repealed')) or d.owner_id=auth.uid())));
drop policy if exists "owners manage sources" on public.legal_sources;
create policy "owners manage sources" on public.legal_sources
for all to authenticated using (document_id is not null and exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()))
with check (document_id is not null and exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()));

drop policy if exists "read amendments for readable documents" on public.amendments;
create policy "read amendments for readable documents" on public.amendments
for select to authenticated using (exists (select 1 from public.legal_documents d where d.id=document_id and ((d.visibility='public' and d.status in ('published','historical','repealed')) or d.owner_id=auth.uid())));
drop policy if exists "owners manage amendments" on public.amendments;
create policy "owners manage amendments" on public.amendments
for all to authenticated using (exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()))
with check (exists (select 1 from public.legal_documents d where d.id=document_id and d.owner_id=auth.uid()));

drop policy if exists "read verified decisions" on public.judicial_decisions;
create policy "read verified decisions" on public.judicial_decisions
for select to authenticated using (status in ('verified','historical'));
drop policy if exists "read citations" on public.citations;
create policy "read citations" on public.citations
for select to authenticated using (true);

drop policy if exists "users manage own folders" on public.folders;
create policy "users manage own folders" on public.folders
for all to authenticated using (user_id=auth.uid()) with check (user_id=auth.uid());
drop policy if exists "users manage own notes" on public.research_notes;
create policy "users manage own notes" on public.research_notes
for all to authenticated using (user_id=auth.uid()) with check (user_id=auth.uid());
drop policy if exists "users read own ingestion jobs" on public.ingestion_jobs;
create policy "users read own ingestion jobs" on public.ingestion_jobs
for select to authenticated using (requested_by=auth.uid());
drop policy if exists "users create own ingestion jobs" on public.ingestion_jobs;
create policy "users create own ingestion jobs" on public.ingestion_jobs
for insert to authenticated with check (requested_by=auth.uid());
drop policy if exists "users read own review events" on public.review_events;
create policy "users read own review events" on public.review_events
for select to authenticated using (user_id=auth.uid());
drop policy if exists "users create own review events" on public.review_events;
create policy "users create own review events" on public.review_events
for insert to authenticated with check (user_id=auth.uid());

-- No anonymous policies are granted. Service-role credentials must never enter browser code.
