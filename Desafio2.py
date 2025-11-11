import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time

# Datos de ejemplo
productos = [
    {'id': 1, 'nombre': 'iPhone 15', 'marca': 'Apple', 'categoria': 'Smartphone', 'precio': 999.99, 'stock': 10, 'disponible': True},
    {'id': 2, 'nombre': 'Samsung Galaxy S24', 'marca': 'Samsung', 'categoria': 'Smartphone', 'precio': 899.99, 'stock': 8, 'disponible': True},
    {'id': 3, 'nombre': 'MacBook Air M3', 'marca': 'Apple', 'categoria': 'Laptop', 'precio': 1299.99, 'stock': 5, 'disponible': True},
    {'id': 4, 'nombre': 'Dell XPS 13', 'marca': 'Dell', 'categoria': 'Laptop', 'precio': 1199.99, 'stock': 0, 'disponible': False},
    {'id': 5, 'nombre': 'Sony WH-1000XM5', 'marca': 'Sony', 'categoria': 'Audífonos', 'precio': 399.99, 'stock': 15, 'disponible': True},
    {'id': 6, 'nombre': 'iPad Air', 'marca': 'Apple', 'categoria': 'Tablet', 'precio': 599.99, 'stock': 3, 'disponible': True},
    {'id': 7, 'nombre': 'Samsung Galaxy Tab', 'marca': 'Samsung', 'categoria': 'Tablet', 'precio': 449.99, 'stock': 0, 'disponible': False},
    {'id': 8, 'nombre': 'AirPods Pro', 'marca': 'Apple', 'categoria': 'Audífonos', 'precio': 249.99, 'stock': 20, 'disponible': True},
    {'id': 9, 'nombre': 'Logitech MX Keys', 'marca': 'Logitech', 'categoria': 'Accesorios', 'precio': 99.99, 'stock': 12, 'disponible': True},
    {'id': 10, 'nombre': 'HP Pavilion', 'marca': 'HP', 'categoria': 'Laptop', 'precio': 799.99, 'stock': 2, 'disponible': True}
]

empleados = [
    {'id': 101, 'nombre': 'Ana', 'apellido': 'García', 'departamento': 'Ventas', 'salario': 35000, 'activo': True},
    {'id': 102, 'nombre': 'Carlos', 'apellido': 'López', 'departamento': 'Técnico', 'salario': 42000, 'activo': True},
    {'id': 103, 'nombre': 'María', 'apellido': 'Rodríguez', 'departamento': 'Ventas', 'salario': 38000, 'activo': False},
    {'id': 104, 'nombre': 'José', 'apellido': 'Martínez', 'departamento': 'Inventario', 'salario': 30000, 'activo': True},
    {'id': 105, 'nombre': 'Laura', 'apellido': 'Hernández', 'departamento': 'Técnico', 'salario': 45000, 'activo': True},
    {'id': 106, 'nombre': 'Pedro', 'apellido': 'Gómez', 'departamento': 'Administración', 'salario': 32000, 'activo': False}
]

class SistemaBusquedaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Búsqueda Integrado")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Variables para filtros
        self.busqueda_var = tk.StringVar()
        self.categoria_var = tk.StringVar(value="Todas")
        self.marca_var = tk.StringVar(value="Todas")
        self.disponible_var = tk.BooleanVar(value=True)
        self.stock_min_var = tk.StringVar(value="0")
        
        # Índices para búsqueda rápida
        self._construir_indices()
        
        self.setup_ui()
        self.mostrar_todos_productos()
        
        # Bind para búsqueda en tiempo real
        self.busqueda_var.trace('w', self.busqueda_tiempo_real)
    
    def _construir_indices(self):
        """Construye índices para búsquedas rápidas"""
        self.categorias = sorted(set(p['categoria'] for p in productos))
        self.marcas = sorted(set(p['marca'] for p in productos))
        self.departamentos = sorted(set(e['departamento'] for e in empleados))
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="🔍 Sistema de Búsqueda Integrado", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame de búsqueda
        search_frame = ttk.LabelFrame(main_frame, text="Búsqueda y Filtros", padding="10")
        search_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        search_frame.columnconfigure(1, weight=1)
        
        # Barra de búsqueda
        ttk.Label(search_frame, text="Buscar:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_entry = ttk.Entry(search_frame, textvariable=self.busqueda_var, width=40)
        self.search_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        # Botón de búsqueda avanzada
        ttk.Button(search_frame, text="Búsqueda Avanzada", 
                  command=self.mostrar_busqueda_avanzada).grid(row=0, column=2)
        
        # Frame de filtros rápidos
        filters_frame = ttk.Frame(search_frame)
        filters_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Filtro por categoría
        ttk.Label(filters_frame, text="Categoría:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.categoria_combo = ttk.Combobox(filters_frame, textvariable=self.categoria_var, 
                                           values=["Todas"] + self.categorias, state="readonly")
        self.categoria_combo.grid(row=0, column=1, sticky=tk.W, padx=(0, 15))
        self.categoria_combo.bind('<<ComboboxSelected>>', self.aplicar_filtros)
        
        # Filtro por marca
        ttk.Label(filters_frame, text="Marca:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.marca_combo = ttk.Combobox(filters_frame, textvariable=self.marca_var, 
                                       values=["Todas"] + self.marcas, state="readonly")
        self.marca_combo.grid(row=0, column=3, sticky=tk.W, padx=(0, 15))
        self.marca_combo.bind('<<ComboboxSelected>>', self.aplicar_filtros)
        
        # Filtro de disponibilidad
        self.disponible_check = ttk.Checkbutton(filters_frame, text="Solo disponibles", 
                                               variable=self.disponible_var,
                                               command=self.aplicar_filtros)
        self.disponible_check.grid(row=0, column=4, sticky=tk.W, padx=(0, 15))
        
        # Botones de módulo
        module_frame = ttk.Frame(main_frame)
        module_frame.grid(row=2, column=0, sticky=(tk.W, tk.N, tk.S), pady=(0, 10))
        
        ttk.Button(module_frame, text="📦 Productos", 
                  command=self.mostrar_modulo_productos, width=15).grid(row=0, column=0, pady=2)
        ttk.Button(module_frame, text="👥 Empleados", 
                  command=self.mostrar_modulo_empleados, width=15).grid(row=1, column=0, pady=2)
        ttk.Button(module_frame, text="📊 Estadísticas", 
                  command=self.mostrar_estadisticas, width=15).grid(row=2, column=0, pady=2)
        ttk.Button(module_frame, text="🔄 Limpiar", 
                  command=self.limpiar_filtros, width=15).grid(row=3, column=0, pady=2)
        
        # Frame de resultados
        results_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="5")
        results_frame.grid(row=2, column=1, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Treeview para resultados
        self.tree = ttk.Treeview(results_frame, show='headings')
        
        # Scrollbars
        v_scroll = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scroll = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scroll.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Frame de información
        info_frame = ttk.Frame(main_frame)
        info_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E))
        
        self.info_label = ttk.Label(info_frame, text="Listos para buscar...")
        self.info_label.grid(row=0, column=0, sticky=tk.W)
        
        # Barra de progreso para búsquedas largas
        self.progress = ttk.Progressbar(info_frame, mode='indeterminate')
        
        # Estado actual
        self.modulo_actual = "productos"
    
    def mostrar_modulo_productos(self):
        """Cambia al módulo de productos"""
        self.modulo_actual = "productos"
        self.limpiar_resultados()
        self.configurar_columnas_productos()
        self.mostrar_todos_productos()
        self.info_label.config(text="Módulo: Productos - Mostrando todos los productos")
    
    def mostrar_modulo_empleados(self):
        """Cambia al módulo de empleados"""
        self.modulo_actual = "empleados"
        self.limpiar_resultados()
        self.configurar_columnas_empleados()
        self.mostrar_todos_empleados()
        self.info_label.config(text="Módulo: Empleados - Mostrando todos los empleados")
    
    def configurar_columnas_productos(self):
        """Configura las columnas para productos"""
        self.limpiar_resultados()
        columns = ('ID', 'Nombre', 'Marca', 'Categoría', 'Precio', 'Stock', 'Disponible')
        self.tree['columns'] = columns
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, minwidth=50)
        
        # Ajustar anchos específicos
        self.tree.column('Nombre', width=150)
        self.tree.column('Precio', width=80)
    
    def configurar_columnas_empleados(self):
        """Configura las columnas para empleados"""
        self.limpiar_resultados()
        columns = ('ID', 'Nombre', 'Apellido', 'Departamento', 'Salario', 'Activo')
        self.tree['columns'] = columns
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, minwidth=50)
        
        self.tree.column('Nombre', width=100)
        self.tree.column('Apellido', width=100)
    
    def limpiar_resultados(self):
        """Limpia todos los resultados del treeview"""
        for item in self.tree.get_children():
            self.tree.delete(item)
    
    def mostrar_todos_productos(self):
        """Muestra todos los productos"""
        self.configurar_columnas_productos()
        for producto in productos:
            disponible = "✅" if producto['disponible'] and producto['stock'] > 0 else "❌"
            self.tree.insert('', 'end', values=(
                producto['id'],
                producto['nombre'],
                producto['marca'],
                producto['categoria'],
                f"${producto['precio']:.2f}",
                producto['stock'],
                disponible
            ))
        self.info_label.config(text=f"Mostrando {len(productos)} productos")
    
    def mostrar_todos_empleados(self):
        """Muestra todos los empleados"""
        self.configurar_columnas_empleados()
        for empleado in empleados:
            activo = "✅" if empleado['activo'] else "❌"
            self.tree.insert('', 'end', values=(
                empleado['id'],
                empleado['nombre'],
                empleado['apellido'],
                empleado['departamento'],
                f"${empleado['salario']:,}",
                activo
            ))
        self.info_label.config(text=f"Mostrando {len(empleados)} empleados")
    
    def busqueda_tiempo_real(self, *args):
        """Búsqueda en tiempo real mientras se escribe"""
        if hasattr(self, 'search_timer'):
            self.root.after_cancel(self.search_timer)
        
        # Esperar 300ms después de que el usuario deje de escribir
        self.search_timer = self.root.after(300, self.ejecutar_busqueda)
    
    def ejecutar_busqueda(self):
        """Ejecuta la búsqueda con los filtros actuales"""
        texto_busqueda = self.busqueda_var.get().strip().lower()
        
        if self.modulo_actual == "productos":
            self.buscar_productos(texto_busqueda)
        else:
            self.buscar_empleados(texto_busqueda)
    
    def buscar_productos(self, texto_busqueda=""):
        """Busca productos con los filtros aplicados"""
        self.limpiar_resultados()
        self.configurar_columnas_productos()
        
        resultados = []
        
        for producto in productos:
            # Filtro de texto
            coincide_texto = (not texto_busqueda or 
                            texto_busqueda in producto['nombre'].lower() or
                            texto_busqueda in producto['marca'].lower() or
                            texto_busqueda in producto['categoria'].lower())
            
            # Filtro de categoría
            coincide_categoria = (self.categoria_var.get() == "Todas" or 
                                producto['categoria'] == self.categoria_var.get())
            
            # Filtro de marca
            coincide_marca = (self.marca_var.get() == "Todas" or 
                            producto['marca'] == self.marca_var.get())
            
            # Filtro de disponibilidad
            coincide_disponible = (not self.disponible_var.get() or 
                                 (producto['disponible'] and producto['stock'] > 0))
            
            if (coincide_texto and coincide_categoria and 
                coincide_marca and coincide_disponible):
                resultados.append(producto)
        
        # Mostrar resultados
        for producto in resultados:
            disponible = "✅" if producto['disponible'] and producto['stock'] > 0 else "❌"
            self.tree.insert('', 'end', values=(
                producto['id'],
                producto['nombre'],
                producto['marca'],
                producto['categoria'],
                f"${producto['precio']:.2f}",
                producto['stock'],
                disponible
            ))
        
        self.info_label.config(text=f"Encontrados {len(resultados)} productos")
    
    def buscar_empleados(self, texto_busqueda=""):
        """Busca empleados con los filtros aplicados"""
        self.limpiar_resultados()
        self.configurar_columnas_empleados()
        
        resultados = []
        
        for empleado in empleados:
            # Filtro de texto
            nombre_completo = f"{empleado['nombre']} {empleado['apellido']}".lower()
            coincide_texto = (not texto_busqueda or 
                            texto_busqueda in nombre_completo or
                            texto_busqueda in empleado['departamento'].lower())
            
            if coincide_texto:
                resultados.append(empleado)
        
        # Mostrar resultados
        for empleado in resultados:
            activo = "✅" if empleado['activo'] else "❌"
            self.tree.insert('', 'end', values=(
                empleado['id'],
                empleado['nombre'],
                empleado['apellido'],
                empleado['departamento'],
                f"${empleado['salario']:,}",
                activo
            ))
        
        self.info_label.config(text=f"Encontrados {len(resultados)} empleados")
    
    def aplicar_filtros(self, event=None):
        """Aplica los filtros seleccionados"""
        self.ejecutar_busqueda()
    
    def limpiar_filtros(self):
        """Limpia todos los filtros"""
        self.busqueda_var.set("")
        self.categoria_var.set("Todas")
        self.marca_var.set("Todas")
        self.disponible_var.set(True)
        self.stock_min_var.set("0")
        
        if self.modulo_actual == "productos":
            self.mostrar_todos_productos()
        else:
            self.mostrar_todos_empleados()
    
    def mostrar_busqueda_avanzada(self):
        """Muestra diálogo de búsqueda avanzada"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Búsqueda Avanzada")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        ttk.Label(dialog, text="Búsqueda Avanzada", font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Frame de controles
        controls_frame = ttk.Frame(dialog, padding="20")
        controls_frame.pack(fill=tk.BOTH, expand=True)
        
        if self.modulo_actual == "productos":
            self._controles_busqueda_avanzada_productos(controls_frame, dialog)
        else:
            self._controles_busqueda_avanzada_empleados(controls_frame, dialog)
    
    def _controles_busqueda_avanzada_productos(self, parent, dialog):
        """Controles para búsqueda avanzada de productos"""
        # Rango de precios
        precio_frame = ttk.Frame(parent)
        precio_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(precio_frame, text="Precio mínimo:").grid(row=0, column=0, sticky=tk.W)
        precio_min_var = tk.StringVar()
        ttk.Entry(precio_frame, textvariable=precio_min_var, width=10).grid(row=0, column=1, padx=5)
        
        ttk.Label(precio_frame, text="Precio máximo:").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
        precio_max_var = tk.StringVar()
        ttk.Entry(precio_frame, textvariable=precio_max_var, width=10).grid(row=0, column=3, padx=5)
        
        # Stock mínimo
        stock_frame = ttk.Frame(parent)
        stock_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(stock_frame, text="Stock mínimo:").grid(row=0, column=0, sticky=tk.W)
        stock_min_var = tk.StringVar(value="0")
        ttk.Entry(stock_frame, textvariable=stock_min_var, width=10).grid(row=0, column=1, padx=5)
        
        # Botones
        button_frame = ttk.Frame(parent)
        button_frame.pack(pady=20)
        
        def aplicar_avanzada():
            try:
                # Aplicar filtros de precio
                if precio_min_var.get():
                    self.filtro_precio_min = float(precio_min_var.get())
                if precio_max_var.get():
                    self.filtro_precio_max = float(precio_max_var.get())
                if stock_min_var.get():
                    self.stock_min_var.set(stock_min_var.get())
                
                self.busqueda_avanzada_productos()
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        
        ttk.Button(button_frame, text="Aplicar", command=aplicar_avanzada).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def busqueda_avanzada_productos(self):
        """Ejecuta búsqueda avanzada de productos"""
        self.limpiar_resultados()
        self.configurar_columnas_productos()
        
        resultados = []
        
        for producto in productos:
            # Filtros de precio
            precio_ok = True
            if hasattr(self, 'filtro_precio_min'):
                precio_ok = precio_ok and (producto['precio'] >= self.filtro_precio_min)
            if hasattr(self, 'filtro_precio_max'):
                precio_ok = precio_ok and (producto['precio'] <= self.filtro_precio_max)
            
            # Filtro de stock mínimo
            stock_ok = (producto['stock'] >= int(self.stock_min_var.get()))
            
            if precio_ok and stock_ok:
                resultados.append(producto)
        
        # Mostrar resultados
        for producto in resultados:
            disponible = "✅" if producto['disponible'] and producto['stock'] > 0 else "❌"
            self.tree.insert('', 'end', values=(
                producto['id'],
                producto['nombre'],
                producto['marca'],
                producto['categoria'],
                f"${producto['precio']:.2f}",
                producto['stock'],
                disponible
            ))
        
        self.info_label.config(text=f"Búsqueda avanzada: {len(resultados)} productos")
    
    def _controles_busqueda_avanzada_empleados(self, parent, dialog):
        """Controles para búsqueda avanzada de empleados"""
        # Rango de salarios
        salario_frame = ttk.Frame(parent)
        salario_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(salario_frame, text="Salario mínimo:").grid(row=0, column=0, sticky=tk.W)
        salario_min_var = tk.StringVar()
        ttk.Entry(salario_frame, textvariable=salario_min_var, width=10).grid(row=0, column=1, padx=5)
        
        ttk.Label(salario_frame, text="Salario máximo:").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
        salario_max_var = tk.StringVar()
        ttk.Entry(salario_frame, textvariable=salario_max_var, width=10).grid(row=0, column=3, padx=5)
        
        # Filtro por departamento
        depto_frame = ttk.Frame(parent)
        depto_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(depto_frame, text="Departamento:").grid(row=0, column=0, sticky=tk.W)
        depto_var = tk.StringVar(value="Todos")
        depto_combo = ttk.Combobox(depto_frame, textvariable=depto_var, 
                                  values=["Todos"] + self.departamentos, state="readonly")
        depto_combo.grid(row=0, column=1, padx=5)
        
        # Filtro de estado
        estado_var = tk.StringVar(value="Todos")
        ttk.Radiobutton(parent, text="Todos", variable=estado_var, value="Todos").pack(anchor=tk.W)
        ttk.Radiobutton(parent, text="Solo activos", variable=estado_var, value="Activos").pack(anchor=tk.W)
        ttk.Radiobutton(parent, text="Solo inactivos", variable=estado_var, value="Inactivos").pack(anchor=tk.W)
        
        # Botones
        button_frame = ttk.Frame(parent)
        button_frame.pack(pady=20)
        
        def aplicar_avanzada():
            try:
                self.busqueda_avanzada_empleados(
                    salario_min_var.get(),
                    salario_max_var.get(),
                    depto_var.get(),
                    estado_var.get()
                )
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
        
        ttk.Button(button_frame, text="Aplicar", command=aplicar_avanzada).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def busqueda_avanzada_empleados(self, salario_min, salario_max, departamento, estado):
        """Ejecuta búsqueda avanzada de empleados"""
        self.limpiar_resultados()
        self.configurar_columnas_empleados()
        
        resultados = []
        
        for empleado in empleados:
            # Filtro de salario
            salario_ok = True
            if salario_min:
                salario_ok = salario_ok and (empleado['salario'] >= float(salario_min))
            if salario_max:
                salario_ok = salario_ok and (empleado['salario'] <= float(salario_max))
            
            # Filtro de departamento
            depto_ok = (departamento == "Todos" or empleado['departamento'] == departamento)
            
            # Filtro de estado
            estado_ok = True
            if estado == "Activos":
                estado_ok = empleado['activo']
            elif estado == "Inactivos":
                estado_ok = not empleado['activo']
            
            if salario_ok and depto_ok and estado_ok:
                resultados.append(empleado)
        
        # Mostrar resultados
        for empleado in resultados:
            activo = "✅" if empleado['activo'] else "❌"
            self.tree.insert('', 'end', values=(
                empleado['id'],
                empleado['nombre'],
                empleado['apellido'],
                empleado['departamento'],
                f"${empleado['salario']:,}",
                activo
            ))
        
        self.info_label.config(text=f"Búsqueda avanzada: {len(resultados)} empleados")
    
    def mostrar_estadisticas(self):
        """Muestra ventana de estadísticas"""
        stats_window = tk.Toplevel(self.root)
        stats_window.title("Estadísticas del Sistema")
        stats_window.geometry("500x400")
        
        # Frame de estadísticas
        stats_frame = ttk.Frame(stats_window, padding="20")
        stats_frame.pack(fill=tk.BOTH, expand=True)
        
        # Estadísticas de productos
        ttk.Label(stats_frame, text="📊 ESTADÍSTICAS DEL SISTEMA", 
                 font=('Arial', 14, 'bold')).pack(pady=(0, 20))
        
        # Productos
        ttk.Label(stats_frame, text="📦 PRODUCTOS", 
                 font=('Arial', 12, 'bold')).pack(anchor=tk.W)
        
        total_productos = len(productos)
        disponibles = len([p for p in productos if p['disponible'] and p['stock'] > 0])
        sin_stock = len([p for p in productos if p['stock'] == 0])
        valor_inventario = sum(p['precio'] * p['stock'] for p in productos)
        
        stats_text = f"""
        Total de productos: {total_productos}
        Productos disponibles: {disponibles}
        Productos sin stock: {sin_stock}
        Valor del inventario: ${valor_inventario:,.2f}
        
        Distribución por categoría:
        """
        
        # Conteo por categoría
        categorias_count = {}
        for producto in productos:
            cat = producto['categoria']
            categorias_count[cat] = categorias_count.get(cat, 0) + 1
        
        for categoria, count in categorias_count.items():
            stats_text += f"  • {categoria}: {count} productos\n"
        
        # Empleados
        stats_text += f"\n👥 EMPLEADOS\n"
        total_empleados = len(empleados)
        activos = len([e for e in empleados if e['activo']])
        salario_promedio = sum(e['salario'] for e in empleados) / len(empleados) if empleados else 0
        
        stats_text += f"""
        Total de empleados: {total_empleados}
        Empleados activos: {activos}
        Salario promedio: ${salario_promedio:,.2f}
        """
        
        # Mostrar estadísticas en un widget Text
        stats_text_widget = tk.Text(stats_frame, height=20, width=50, wrap=tk.WORD)
        stats_text_widget.insert('1.0', stats_text)
        stats_text_widget.config(state=tk.DISABLED)
        stats_text_widget.pack(fill=tk.BOTH, expand=True)

def main():
    root = tk.Tk()
    app = SistemaBusquedaGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()