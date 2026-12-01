import io
import json

from fdk import response


def handler(ctx, data: io.BytesIO | None = None):
    try:
        raw = data.read(4097) if data is not None else b''
        if len(raw) > 4096:
            raise ValueError('Send a JSON payload of at most 4096 bytes.')
        payload = json.loads(raw)
        if not isinstance(payload, dict) or any(type(payload.get(key)) is not int for key in ('a', 'b')):
            raise ValueError('Send a JSON object with integer fields a and b.')
        body = {'sum': payload['a'] + payload['b']}
        status = 200
    except (UnicodeDecodeError, json.JSONDecodeError):
        body = {'error': 'Send valid JSON with integer fields a and b.'}
        status = 400
    except ValueError as error:
        body = {'error': str(error)}
        status = 400

    return response.Response(ctx, response_data=json.dumps(body),
                             headers={'Content-Type': 'application/json'}, status_code=status)
