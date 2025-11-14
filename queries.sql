-- Line-level join: each order item with payment info
SELECT
  o.order_id,
  o.order_date,
  o.user_id,
  u.name AS user_name,
  u.email AS user_email,
  oi.product_id,
  p.name AS product_name,
  p.category,
  oi.quantity,
  oi.unit_price,
  (oi.quantity * oi.unit_price) AS line_total,
  o.total_amount AS order_total,
  pay.payment_id,
  pay.payment_method,
  pay.payment_status
FROM orders o
LEFT JOIN users u ON o.user_id = u.user_id
LEFT JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN products p ON oi.product_id = p.product_id
LEFT JOIN payments pay ON pay.order_id = o.order_id
ORDER BY o.order_date, o.order_id, oi.order_item_id;

-- Aggregated per-user summary
SELECT
  u.user_id,
  u.name AS user_name,
  u.email,
  COUNT(DISTINCT o.order_id) AS total_orders,
  COALESCE(SUM(CASE WHEN pay.payment_status = 'successful' THEN pay.amount ELSE 0 END), 0) AS total_spent
FROM users u
LEFT JOIN orders o ON o.user_id = u.user_id
LEFT JOIN payments pay ON pay.order_id = o.order_id
GROUP BY u.user_id, u.name, u.email
ORDER BY total_spent DESC;
