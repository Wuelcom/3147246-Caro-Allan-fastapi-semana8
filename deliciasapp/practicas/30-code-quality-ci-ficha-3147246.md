# 🍽️ DeliciasApp - Gestión de Datos + Code Quality
**Aprendiz:** CARO CASTILLO  
**Ficha:** 3147246  
**Dominio:** Tipo A  
**Proyecto:** Restaurante Gourmet *DeliciasApp*  

---

## 🎯 Objetivo
Garantizar la **correcta gestión de datos** en la aplicación *DeliciasApp* y aplicar prácticas de **calidad de código (Code Quality)** para asegurar que el sistema sea mantenible, escalable y confiable.

---

## 🗄️ Gestión de Datos

### 🔹 Diseño de Base de Datos (ejemplo en MySQL)

```sql
CREATE DATABASE deliciasapp;

USE deliciasapp;

-- Tabla de clientes
CREATE TABLE clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE,
    telefono VARCHAR(20)
);

-- Tabla de platos del menú
CREATE TABLE menu (
    id_plato INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    categoria VARCHAR(50)
);

-- Tabla de pedidos
CREATE TABLE pedidos (
    id_pedido INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2),
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
);
