-- Find overlapping dock appointments in minutes since midnight.
SELECT a.booking AS first,b.booking AS second,MIN(a.end_min,b.end_min)-MAX(a.start_min,b.start_min) AS overlap_minutes
FROM observations AS a
JOIN observations AS b ON a.dock = b.dock AND a.booking < b.booking
    AND a.start_min < b.end_min AND b.start_min < a.end_min
ORDER BY first;
