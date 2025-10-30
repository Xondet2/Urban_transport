import networkx as nx
import matplotlib.pyplot as plt

# Caso de Estudio: Red de Transporte Urbano de Pasto
# Representa las rutas de buses entre diferentes barrios de la ciudad

class UrbanTransportNetwork:
    def __init__(self):
        self.graph = nx.Graph()
        self.directed_graph = nx.DiGraph()
        
    def load_routes_from_file(self, filename):
        """Carga las rutas desde un archivo de texto"""
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    parts = line.split(',')
                    if len(parts) == 4:
                        origin = parts[0].strip()
                        destination = parts[1].strip()
                        distance = float(parts[2].strip())
                        time = int(parts[3].strip())
                        
                        # Grafo no dirigido (rutas bidireccionales)
                        self.graph.add_edge(origin, destination, 
                                          distance=distance, 
                                          time=time)
                        
                        # Grafo dirigido (rutas con direccion especifica)
                        self.directed_graph.add_edge(origin, destination,
                                                    distance=distance,
                                                    time=time)
    
    def add_route(self, origin, destination, distance, time):
        """Agrega una nueva ruta al sistema"""
        self.graph.add_edge(origin, destination, distance=distance, time=time)
        self.directed_graph.add_edge(origin, destination, distance=distance, time=time)
        print(f"Ruta agregada: {origin} -> {destination} ({distance}km, {time}min)")
    
    def show_network_information(self):
        """Muestra informacion general de la red de transporte"""
        print("\n" + "="*60)
        print("INFORMACION DE LA RED DE TRANSPORTE URBANO")
        print("="*60)
        print(f"Total de paraderos: {self.graph.number_of_nodes()}")
        print(f"Total de rutas: {self.graph.number_of_edges()}")
        print(f"\nParaderos en la red:")
        for i, node in enumerate(self.graph.nodes(), 1):
            connections = self.graph.degree(node)
            print(f"   {i}. {node} ({connections} conexiones)")
    
    def find_shortest_route(self, origin, destination):
        """Encuentra la ruta mas corta entre dos paraderos"""
        try:
            # Por distancia
            route_distance = nx.shortest_path(self.graph, origin, destination, weight='distance')
            total_distance = nx.shortest_path_length(self.graph, origin, destination, weight='distance')
            
            # Por tiempo
            route_time = nx.shortest_path(self.graph, origin, destination, weight='time')
            total_time = nx.shortest_path_length(self.graph, origin, destination, weight='time')
            
            print(f"\nRUTAS DE {origin} -> {destination}")
            print("-" * 60)
            print(f"Ruta mas corta por distancia:")
            print(f"   {' -> '.join(route_distance)}")
            print(f"   Distancia total: {total_distance:.2f} km")
            
            print(f"\nRuta mas rapida por tiempo:")
            print(f"   {' -> '.join(route_time)}")
            print(f"   Tiempo total: {total_time} minutos")
            
        except nx.NetworkXNoPath:
            print(f"No existe ruta entre {origin} y {destination}")
    
    def analyze_central_stop(self):
        """Identifica el paradero mas central de la red"""
        centrality = nx.degree_centrality(self.graph)
        central_stop = max(centrality, key=centrality.get)
        
        print(f"\nPARADERO MAS CENTRAL DE LA RED")
        print("-" * 60)
        print(f"   {central_stop}")
        print(f"   Indice de centralidad: {centrality[central_stop]:.3f}")
        print(f"   Este paradero es clave para el transporte en la ciudad")
    
    def verify_connectivity(self):
        """Verifica si todos los paraderos estan conectados"""
        if nx.is_connected(self.graph):
            print("\nLa red esta completamente conectada")
            print("   Todos los paraderos son accesibles desde cualquier punto")
        else:
            print("\nLa red NO esta completamente conectada")
            components = list(nx.connected_components(self.graph))
            print(f"   Hay {len(components)} componentes separados")
    
    def visualize_network(self):
        """Visualiza la red de transporte"""
        plt.figure(figsize=(16, 10))
        
        # Grafo no dirigido
        plt.subplot(1, 2, 1)
        pos = nx.spring_layout(self.graph, k=2, iterations=50, seed=42)
        
        nx.draw(self.graph, pos, 
                with_labels=True,
                node_color='lightblue',
                node_size=3000,
                font_size=8,
                font_weight='bold',
                edge_color='gray',
                width=2,
                arrows=False)
        
        # Etiquetas de distancia
        edge_labels = nx.get_edge_attributes(self.graph, 'distance')
        edge_labels = {k: f"{v}km" for k, v in edge_labels.items()}
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels, font_size=7)
        
        plt.title("Red de Transporte Urbano\n(Rutas Bidireccionales)", 
                 fontsize=14, fontweight='bold')
        
        # Grafo dirigido
        plt.subplot(1, 2, 2)
        pos2 = nx.spring_layout(self.directed_graph, k=2, iterations=50, seed=42)
        
        nx.draw(self.directed_graph, pos2,
                with_labels=True,
                node_color='lightcoral',
                node_size=3000,
                font_size=8,
                font_weight='bold',
                edge_color='darkred',
                width=2,
                arrows=True,
                arrowsize=20,
                arrowstyle='->')
        
        # Etiquetas de tiempo
        edge_labels2 = nx.get_edge_attributes(self.directed_graph, 'time')
        edge_labels2 = {k: f"{v}min" for k, v in edge_labels2.items()}
        nx.draw_networkx_edge_labels(self.directed_graph, pos2, edge_labels2, font_size=7)
        
        plt.title("Red de Transporte Urbano\n(Rutas con Tiempo de Viaje)", 
                 fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('red_transporte_pasto.png', dpi=300, bbox_inches='tight')
        print("\nGrafico guardado como 'red_transporte_pasto.png'")
        plt.show()


# PROGRAMA PRINCIPAL
def main():
    print("\n" + "="*60)
    print("SISTEMA DE TRANSPORTE URBANO - PASTO")
    print("="*60)
    
    # Crear instancia del sistema
    system = UrbanTransportNetwork()
    
    # Cargar rutas desde archivo
    try:
        system.load_routes_from_file('dat.txt')
        print("Rutas cargadas correctamente desde 'data.txt'")
    except FileNotFoundError:
        print("Archivo 'data.txt' no encontrado")
        print("Creando rutas de ejemplo...")
        
        # Rutas de ejemplo si no existe el archivo
        routes = [
            ("Centro", "Universidad", 2.5, 10),
            ("Centro", "Terminal", 3.2, 15),
            ("Centro", "San Juan", 1.8, 8),
            ("Universidad", "Pandiaco", 4.1, 20),
            ("Terminal", "Pandiaco", 5.5, 25),
            ("San Juan", "La Carolina", 2.3, 12),
            ("La Carolina", "Pandiaco", 3.7, 18),
            ("Terminal", "San Juan", 2.9, 14),
        ]
        
        for origin, destination, dist, time in routes:
            system.add_route(origin, destination, dist, time)
    
    # Analisis de la red
    system.show_network_information()
    system.verify_connectivity()
    system.analyze_central_stop()
    
    # Busqueda de rutas
    print("\n" + "="*60)
    print("BUSQUEDA DE RUTAS")
    print("="*60)
    system.find_shortest_route("Centro", "Pandiaco")
    system.find_shortest_route("Universidad", "La Carolina")
    
    # Visualizar la red
    print("\n" + "="*60)
    print("GENERANDO VISUALIZACION...")
    print("="*60)
    system.visualize_network()


if __name__ == "__main__":
    main()