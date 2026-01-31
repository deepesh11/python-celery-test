from task import add
result = add.delay(4, 6)

print('Task submitted, waiting for result...')
print('Result:', result.get(timeout=10))