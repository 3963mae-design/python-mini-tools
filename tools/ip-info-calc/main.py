import argparse, ipaddress

def main():
    p = argparse.ArgumentParser(description="IPv4/IPv6 CIDR subnet calculator.")
    p.add_argument("cidr", help="e.g. 192.168.1.0/24")
    args = p.parse_args()
    net = ipaddress.ip_network(args.cidr, strict=False)
    print(f"Network:   {net.network_address}")
    print(f"Broadcast: {net.broadcast_address}")
    print(f"Netmask:   {net.netmask}")
    print(f"Addresses: {net.num_addresses}")

if __name__ == "__main__":
    main()
