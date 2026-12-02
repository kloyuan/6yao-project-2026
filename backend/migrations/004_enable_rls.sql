-- ============================================================
-- 004_enable_rls.sql
-- 开启行级安全且不添加任何策略：公开密钥无法读写这些表，
-- 后端使用的 secret / service_role 密钥不受影响。（可重复执行）
-- ============================================================

ALTER TABLE divinations            ENABLE ROW LEVEL SECURITY;
ALTER TABLE divination_lines       ENABLE ROW LEVEL SECURITY;
ALTER TABLE interpretations        ENABLE ROW LEVEL SECURITY;
ALTER TABLE followup_conversations ENABLE ROW LEVEL SECURITY;
ALTER TABLE followup_messages      ENABLE ROW LEVEL SECURITY;
