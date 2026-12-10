from dataclasses import dataclass

@dataclasses(frozen=True,slots= true)
class SystemConfiguration:
  hostname:str
  operating_system:str
  processor_cores:int
  memory_gb:float
  is_virtual_machine:bool

def collect_configuration() -> SystemConfiguration:
  
  hostname_system = input("Enter hostname").strip()
  operating_system= input("Enter operating system:")

  processor_cores =int(input("Enter processor cores:")
  memory_gb =float(input("Enter memory (GB): "))

is_virtual_machine=(input("IS thisma virtual machine: (yes/no): ").strip().casefload() =="yes"
                   )
if not hostname or not operating_system:
  raise valueError









if __name__ = __main__*:
  main


                    
