from rest_framework.renderers import JSONRenderer

class CustomJSONRenderer(JSONRenderer):
    def render(self, data, accepted_media_type=None, renderer_context=None):
        response = renderer_context.get('response') if renderer_context else None
        
        # Determine status dynamically based on HTTP status code
        status_text = 'success'
        if response and response.status_code >= 400:
            status_text = 'error'

        # Don't wrap Swagger/Spectacular schema views
        view = renderer_context.get('view') if renderer_context else None
        if view and view.__class__.__name__ in ['SpectacularAPIView', 'SpectacularSwaggerView', 'SpectacularRedocView']:
            return super().render(data, accepted_media_type, renderer_context)

        # Ensure we don't double wrap if already formatted (e.g., from custom login/register)
        if isinstance(data, dict) and 'status' in data and 'message' in data and 'data' in data:
            return super().render(data, accepted_media_type, renderer_context)

        # Wrap standard payload
        wrapped_data = {
            'status': status_text,
            'message': 'Success' if status_text == 'success' else 'An error occurred',
            'data': data
        }
        
        # Handle cases where `data` might naturally contain a 'detail' key from DRF exceptions
        if status_text == 'error' and isinstance(data, dict) and 'detail' in data:
            wrapped_data['message'] = data.pop('detail')
            if not data: # if detail was the only thing, clear the empty dict
                 wrapped_data['data'] = None

        return super().render(wrapped_data, accepted_media_type, renderer_context)
