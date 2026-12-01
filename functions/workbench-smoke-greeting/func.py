import io
import json
import os

from fdk import response


def handler(ctx, data: io.BytesIO | None = None):
    try:
        raw = data.read(4097) if data is not None else b''
        if len(raw) > 4096:
            raise ValueError('Use a JSON payload of at most 4096 bytes.')
        payload = json.loads(raw) if raw.strip() else {}
        if not isinstance(payload, dict):
            raise ValueError('Send a JSON object with an optional name.')
        name = payload.get('name', 'World')
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 80:
            raise ValueError('Name must be a string of 1 to 80 characters.')
        prefix = os.environ.get('GREETING_PREFIX', '').strip() or 'Hello there'
        result = {'message': f'{prefix}, {name.strip()}!'}
        status = 200
    except (UnicodeDecodeError, json.JSONDecodeError):
        result = {'error': 'Send a valid JSON object.'}
        status = 400
    except ValueError as error:
        result = {'error': str(error)}
        status = 400

    return response.Response(ctx, response_data=json.dumps(result),
                             headers={'Content-Type': 'application/json'}, status_code=status)
