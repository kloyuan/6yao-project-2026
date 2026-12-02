-- ============================================================
-- 003_restructure_interpretation_fields.sql
-- 精简解读结构：本卦解读 / 变数 / 建议
-- ============================================================

-- ─── interpretations 表：合并动爻分析与变卦趋势为 change_reading ──

ALTER TABLE interpretations
  RENAME COLUMN changing_lines_analysis TO change_reading;

ALTER TABLE interpretations
  DROP COLUMN IF EXISTS changed_hexagram_trend;

ALTER TABLE interpretations
  RENAME COLUMN category_advice TO advice;
