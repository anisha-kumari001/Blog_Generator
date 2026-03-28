import traceback
import sys
import asyncio
import logging

logging.basicConfig(level=logging.ERROR)

from src.blog_generator import blog_generator

async def main():
    try:
        print("Starting generation...")
        result = await blog_generator.generate_blog_post('GenAI summary')
        print(f"Result: {result}")
    except Exception as e:
        print(f"Error occurred: {e}")
        traceback.print_exc(file=sys.stdout)

if __name__ == "__main__":
    asyncio.run(main())
