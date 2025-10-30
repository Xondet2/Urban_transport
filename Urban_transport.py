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
        fig = plt.figure(figsize=(24, 12))
        
        # Grafo no dirigido con layout circular
        ax1 = plt.subplot(1, 3, 1)
        pos_circular = nx.circular_layout(self.graph)
        
        degrees = dict(self.graph.degree())
        node_sizes = [degrees[node] * 80 + 200 for node in self.graph.nodes()]
        
        nx.draw_networkx_edges(self.graph, pos_circular,
                              edge_color='gray',
                              width=1,
                              alpha=0.4)
        
        nx.draw_networkx_nodes(self.graph, pos_circular,
                              node_color='lightblue',
                              node_size=node_sizes,
                              edgecolors='black',
                              linewidths=2)
        
        nx.draw_networkx_labels(self.graph, pos_circular,
                               font_size=5,
                               font_weight='bold')
        
        plt.title(f"Vista Circular\n{self.graph.number_of_edges()} Conexiones", 
                 fontsize=11, fontweight='bold')
        plt.axis('off')
        
        # Grafo no dirigido con layout optimizado
        ax2 = plt.subplot(1, 3, 2)
        pos = nx.kamada_kawai_layout(self.graph)
        
        nx.draw_networkx_edges(self.graph, pos,
                              edge_color='gray',
                              width=1.5,
                              alpha=0.6)
        
        nx.draw_networkx_nodes(self.graph, pos,
                              node_color='lightblue',
                              node_size=node_sizes,
                              edgecolors='black',
                              linewidths=2)
        
        nx.draw_networkx_labels(self.graph, pos,
                               font_size=6,
                               font_weight='bold')
        
        plt.title(f"Red de Transporte - No Dirigido\n{self.graph.number_of_nodes()} Paraderos", 
                 fontsize=11, fontweight='bold')
        plt.axis('off')
        
        # Grafo dirigido
        ax3 = plt.subplot(1, 3, 3)
        pos2 = nx.kamada_kawai_layout(self.directed_graph)
        
        degrees2 = dict(self.directed_graph.degree())
        node_sizes2 = [degrees2[node] * 80 + 200 for node in self.directed_graph.nodes()]
        
        nx.draw_networkx_edges(self.directed_graph, pos2,
                              edge_color='darkred',
                              width=1.5,
                              alpha=0.5,
                              arrows=True,
                              arrowsize=12,
                              arrowstyle='->',
                              connectionstyle='arc3,rad=0.1')
        
        nx.draw_networkx_nodes(self.directed_graph, pos2,
                              node_color='lightcoral',
                              node_size=node_sizes2,
                              edgecolors='darkred',
                              linewidths=2)
        
        nx.draw_networkx_labels(self.directed_graph, pos2,
                               font_size=6,
                               font_weight='bold')
        
        plt.title(f"Red de Transporte - Dirigido\n{self.directed_graph.number_of_edges()} Rutas", 
                 fontsize=11, fontweight='bold')
        plt.axis('off')
        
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
        system.load_routes_from_file('data.txt')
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