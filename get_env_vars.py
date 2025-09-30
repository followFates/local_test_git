#!/usr/bin/env python3
"""
Script to display all environment variables in various formats
"""

import os
import json
import sys
from typing import Dict, Any


def get_all_env_vars() -> Dict[str, str]:
    """Get all environment variables as a dictionary"""
    return dict(os.environ)


def print_env_vars_table(env_vars: Dict[str, str], max_value_length: int = 80):
    """Print environment variables in a table format"""
    print("Environment Variables:")
    print("=" * 100)
    print(f"{'Variable Name':<30} | {'Value'}")
    print("-" * 100)
    
    for key in sorted(env_vars.keys()):
        value = env_vars[key]
        if len(value) > max_value_length:
            display_value = value[:max_value_length-3] + "..."
        else:
            display_value = value
        print(f"{key:<30} | {display_value}")


def save_env_vars_to_file(env_vars: Dict[str, str], filename: str = "environment_variables.json"):
    """Save environment variables to a JSON file"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(env_vars, f, indent=2, ensure_ascii=False)
        print(f"\nEnvironment variables saved to: {filename}")
    except Exception as e:
        print(f"Error saving to file: {e}")


def search_env_vars(env_vars: Dict[str, str], search_term: str):
    """Search for environment variables containing a specific term"""
    matches = {}
    search_term_lower = search_term.lower()
    
    for key, value in env_vars.items():
        if (search_term_lower in key.lower() or 
            search_term_lower in value.lower()):
            matches[key] = value
    
    if matches:
        print(f"\nEnvironment variables matching '{search_term}':")
        print("-" * 50)
        for key, value in matches.items():
            print(f"{key}: {value}")
    else:
        print(f"No environment variables found matching '{search_term}'")


def main():
    """Main function"""
    env_vars = get_all_env_vars()
    
    print(f"Total environment variables: {len(env_vars)}\n")
    
    # Print all environment variables
    print_env_vars_table(env_vars)
    
    # Save to JSON file
    save_env_vars_to_file(env_vars)
    
    # Show some statistics
    print(f"\nStatistics:")
    print(f"- Total variables: {len(env_vars)}")
    print(f"- Average key length: {sum(len(k) for k in env_vars.keys()) / len(env_vars):.1f}")
    print(f"- Average value length: {sum(len(v) for v in env_vars.values()) / len(env_vars):.1f}")
    
    # Show PATH breakdown if it exists
    if 'PATH' in env_vars:
        paths = env_vars['PATH'].split(':')
        print(f"\nPATH contains {len(paths)} directories:")
        for i, path in enumerate(paths[:10], 1):  # Show first 10
            print(f"  {i:2d}. {path}")
        if len(paths) > 10:
            print(f"  ... and {len(paths) - 10} more")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # If argument provided, search for it
        search_term = sys.argv[1]
        env_vars = get_all_env_vars()
        search_env_vars(env_vars, search_term)
    else:
        main()