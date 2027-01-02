"""Prints every measured number in the entry. Run: python reproduce.py"""
import heights
import laser
import radar_fall
import refill

if __name__ == "__main__":
    laser.main()
    radar_fall.main()
    heights.main()
    refill.main()
