"""Fictional hospital IT example using demonstration network rates.

One byte contains 8 bits. One megabit contains 1,000,000 bits.
An imaging workstation uploads scan files to the hospital's archive server.
"""


def bytes_per_second_to_mbps(bytes_per_second):
    """Convert a transfer rate in bytes per second to megabits per second."""
    return bytes_per_second * 8 / 1_000_000


def mbps_to_bytes_per_second(mbps):
    """Convert megabits per second to bytes per second."""
    return mbps * 1_000_000 / 8


if __name__ == "__main__":
    # Suppose the imaging workstation uploads 10,000,000 bytes each second.
    scan_upload_bytes_per_second = 10_000_000
    scan_upload_mbps = bytes_per_second_to_mbps(scan_upload_bytes_per_second)
    print("Hospital imaging upload — demonstration values")
    print(f"{scan_upload_bytes_per_second:,} bytes/second = {scan_upload_mbps:g} megabits/second")

    print()

    # Convert a fictional 100-megabit connection into the upload tool's units.
    connection_mbps = 100
    connection_bytes_per_second = mbps_to_bytes_per_second(connection_mbps)
    print("Example hospital connection speed")
    print(f"{connection_mbps:g} megabits/second = {connection_bytes_per_second:,.0f} bytes/second")
