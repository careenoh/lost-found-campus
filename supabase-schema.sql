-- Run this file in Supabase Dashboard > SQL Editor.
create extension if not exists pgcrypto;

create table if not exists public.campus_items (
  id uuid primary key default gen_random_uuid(),
  title text not null check (char_length(title) between 3 and 120),
  category text not null,
  status text not null check (status in ('lost', 'found')),
  item_date date not null,
  location text not null check (char_length(location) between 2 and 200),
  description text not null check (char_length(description) between 10 and 2000),
  reporter text not null check (char_length(reporter) between 2 and 120),
  contact text not null check (char_length(contact) between 3 and 200),
  image_url text,
  recovered boolean not null default false,
  created_at timestamptz not null default now()
);

create table if not exists public.admin_users (
  user_id uuid primary key references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);

create index if not exists campus_items_created_at_idx on public.campus_items (created_at desc);
create index if not exists campus_items_status_idx on public.campus_items (status, recovered);
create index if not exists campus_items_category_idx on public.campus_items (category);

grant select, insert on public.campus_items to anon, authenticated;
grant update, delete on public.campus_items to authenticated;
grant select on public.admin_users to authenticated;

alter table public.campus_items enable row level security;
alter table public.admin_users enable row level security;

drop policy if exists "Anyone can view campus items" on public.campus_items;
create policy "Anyone can view campus items"
  on public.campus_items for select to anon, authenticated using (true);

drop policy if exists "Anyone can report an item" on public.campus_items;
create policy "Anyone can report an item"
  on public.campus_items for insert to anon, authenticated
  with check (recovered = false);

drop policy if exists "Admins can update campus items" on public.campus_items;
create policy "Admins can update campus items"
  on public.campus_items for update to authenticated
  using (exists (select 1 from public.admin_users where user_id = (select auth.uid())))
  with check (exists (select 1 from public.admin_users where user_id = (select auth.uid())));

drop policy if exists "Admins can delete campus items" on public.campus_items;
create policy "Admins can delete campus items"
  on public.campus_items for delete to authenticated
  using (exists (select 1 from public.admin_users where user_id = (select auth.uid())));

drop policy if exists "Admins can read their own access record" on public.admin_users;
create policy "Admins can read their own access record"
  on public.admin_users for select to authenticated
  using (user_id = (select auth.uid()));

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('item-images', 'item-images', true, 4194304, array['image/jpeg','image/png','image/webp','image/gif'])
on conflict (id) do update set public = true, file_size_limit = 4194304,
  allowed_mime_types = array['image/jpeg','image/png','image/webp','image/gif'];

drop policy if exists "Anyone can view item images" on storage.objects;
create policy "Anyone can view item images"
  on storage.objects for select to anon, authenticated
  using (bucket_id = 'item-images');

drop policy if exists "Anyone can upload item images" on storage.objects;
create policy "Anyone can upload item images"
  on storage.objects for insert to anon, authenticated
  with check (bucket_id = 'item-images');

drop policy if exists "Admins can delete item images" on storage.objects;
create policy "Admins can delete item images"
  on storage.objects for delete to authenticated
  using (bucket_id = 'item-images' and exists (
    select 1 from public.admin_users where user_id = (select auth.uid())
  ));

-- Optional demo data. Run once; the fixed IDs prevent duplicate inserts.
insert into public.campus_items
  (id, title, category, status, item_date, location, description, reporter, contact, recovered)
values
  ('00000000-0000-4000-8000-000000000001','MacBook Pro 13-inch','Elektroniki','lost','2026-12-28','Chuo cha Computer Science','Laptop yenye sticker ya blue na nyeusi kwenye cover.','Amina M.','amina@example.com',false),
  ('00000000-0000-4000-8000-000000000002','Kadi ya usajili','Vifaa vya kibinafsi','found','2026-12-27','Maktaba - Level 2','Kadi ya mwanafunzi imepatikana kwenye meza ya kusomea.','Juma K.','0712 000 000',false),
  ('00000000-0000-4000-8000-000000000003','Simu ya Samsung Galaxy','Elektroniki','found','2026-12-26','Dining Hall','Simu nyeusi ya Samsung ndani ya kipochi cha kijani.','Neema S.','neema@example.com',true),
  ('00000000-0000-4000-8000-000000000004','Mkoba mwekundu','Mavazi','lost','2026-12-25','Uwanja wa michezo','Mkoba mdogo mwekundu wenye zipper ya dhahabu.','David P.','0788 000 000',false),
  ('00000000-0000-4000-8000-000000000005','Vitabu vya Web Technologies','Vitabu','found','2026-12-24','Lecture Room 12','Seti ya vitabu viwili vya Web Technologies.','Fatma A.','fatma@example.com',false),
  ('00000000-0000-4000-8000-000000000006','Funguo za chumba','Vingine','lost','2026-12-23','Hostel B - Barabara','Fungu la funguo 3 lenye keychain ya buluu.','John M.','0799 000 000',true)
on conflict (id) do nothing;

-- To grant admin access, first create a user in Supabase Authentication,
-- then run: insert into public.admin_users (user_id) values ('AUTH_USER_UUID');
