USE ecommerce;

-- 1. Top clients par dépenses
SELECT 
    c.name,
    c.city,
    COUNT(o.order_id) AS Nb_Commandes,
    ROUND(SUM(p.amount), 2) AS Total_Depenses
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN payments p ON o.order_id = p.order_id
GROUP BY c.name, c.city
ORDER BY Total_Depenses DESC;

-- 2. Produits jamais vendus
SELECT product_name, category, price
FROM products
WHERE product_id NOT IN (
    SELECT DISTINCT product_id FROM order_items
);

-- 3. Ventes par catégorie
SELECT 
    p.category,
    COUNT(oi.item_id) AS Nb_Articles,
    SUM(oi.quantity) AS Quantite_Totale,
    ROUND(SUM(oi.quantity * p.price), 2) AS CA_Total
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY CA_Total DESC;

-- 4. Ventes mensuelles
SELECT 
    YEAR(o.order_date) AS Annee,
    MONTH(o.order_date) AS Mois,
    COUNT(o.order_id) AS Nb_Commandes,
    ROUND(SUM(p.amount), 2) AS Revenue
FROM orders o
JOIN payments p ON o.order_id = p.order_id
GROUP BY YEAR(o.order_date), MONTH(o.order_date)
ORDER BY Annee, Mois;

-- 5. Panier moyen par client
SELECT 
    c.name,
    ROUND(AVG(p.amount), 2) AS Panier_Moyen
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN payments p ON o.order_id = p.order_id
GROUP BY c.name
ORDER BY Panier_Moyen DESC;