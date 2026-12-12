-- What snacks does the furry
-- pet enjoy?
SELECT id, text
FROM pages
WHERE text LIKE '%snack%'
   OR text LIKE '%furry%'
   OR text LIKE '%pet%'
   OR text LIKE '%enjoy%';
