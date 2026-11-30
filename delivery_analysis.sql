WITH numbered_reviews AS (
    SELECT
        order_id,
        review_score,
        ROW_NUMBER() OVER (
            PARTITION BY order_id
            ORDER BY review_answer_timestamp DESC, review_id
        ) AS rn
    FROM public.reviews
),
rated_orders AS (
    SELECT
        o.order_delivered_customer_date::date
            - o.order_estimated_delivery_date::date AS days_late,
        r.review_score
    FROM public.orders AS o
    JOIN numbered_reviews AS r ON r.order_id = o.order_id AND r.rn = 1
    WHERE o.order_status = 'delivered'
      AND o.order_delivered_customer_date IS NOT NULL
      AND o.order_estimated_delivery_date IS NOT NULL
),
delivery_groups AS (
    SELECT
        days_late,
        review_score,
        CASE
            WHEN days_late <= 0 THEN 'Вовремя'
            WHEN days_late <= 2 THEN '1–2 дня'
            WHEN days_late <= 7 THEN '3–7 дней'
            ELSE '8+ дней'
        END AS delivery_group
    FROM rated_orders
)
SELECT
    delivery_group,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE review_score <= 2) AS low_rated_orders,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE review_score <= 2) / COUNT(*),
        1
    ) AS low_rating_pct
FROM delivery_groups
GROUP BY delivery_group
ORDER BY MIN(days_late);