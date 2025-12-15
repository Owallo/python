import collector

def Afficher_system_info():
    system_info = collector.collecter_system_info()
    print("System Information:")
    for i, value in system_info.items():
        print(f"{i}: {value}")

def Afficher_cpu_info():
    cpu_info = collector.collecter_cpu_info()
    print("\nCPU Information:")
    for i, value in cpu_info.items():
        print(f"{i}: {value}")

def Afficher_memory_info():
    memory_info = collector.collecter_memory_info()
    print("\nMemoire Information:")
    for i, value in memory_info.items():
        if i == "total" or i == "utilise":
            value = conversion_octet(value)
        print(f"{i}: {value}")

def Afficher_disk_info():
    disk_info = collector.collecter_disk_info()
    print("\nDisk Information:")
    for i, value in disk_info.items():
        if i == "total" or i == "utilise" or i == "disponible":
            value = conversion_octet(value)
        print(f"{i}: {value}")

def afficher_all_info():
    all_info = collector.collect_all_info()
    print("\nAll System Information:")
    for i, value in all_info.items():
        print(f"{i}: {value}")


def conversion_octet(nbre : int | str):
    nbre = int(int(nbre) / 10**9 * 100)/100
    return nbre

if __name__ == "__main__":
    Afficher_system_info()
    Afficher_cpu_info()
    Afficher_memory_info()
    Afficher_disk_info()
    afficher_all_info()
    