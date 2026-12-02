-- ============================================================
-- 005_grant_service_role.sql
-- 新版 Supabase 项目不再自动给 API 角色授权表权限。
-- 只授权给后端使用的 service_role；公开密钥（anon）仍无法访问。（可重复执行）
-- ============================================================

GRANT USAGE ON SCHEMA public TO service_role;

GRANT SELECT, INSERT, UPDATE, DELETE ON
  divinations,
  divination_lines,
  interpretations,
  followup_conversations,
  followup_messages
TO service_role;
