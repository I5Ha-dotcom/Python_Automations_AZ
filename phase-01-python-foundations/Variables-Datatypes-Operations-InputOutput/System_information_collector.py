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
  raise valueError("Hostname and OS cannot be empty.")

if processor_cores<=0 or memory_gb<=0:
  rasise ValueError("Hardware values must be positive.")

return SystemConfiguration( hostname=hostname, operating_system= operating_system, processor_cores= processor_cores,memory_gb= memory_gb ,is_virtual_machine=is_virtual_machine,)

def display_report(config:SystemConfiguration) -> None:
  print("\n" + "=" * 45)
  print("         SYSTEM CONFIGURATION")
  print("="*45)

print(f"Hostname        : (config.hostname}")
print(f"Operating System: {config.operating_system}")
print(f"Processor Cores : {config.processor_cores}")
print(f"Memory          : {config.memory_gb:.2f} GB")
print(f"Virtual Machine : {config.is_virtual_machine}")

print("=" *45)


def main() -> None:
  try:
    configuration = collect_configturation()
    display_report(configuration)

  except valueError as error:
    print(f"Configuration error :{error}")


if __name__ = __main__*:
  main


                    
