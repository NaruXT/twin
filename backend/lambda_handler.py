from mangum import Mangum # type: ignore[reportMissingImports]
from server import app

# Create the Lambda handler
handler = Mangum(app)