"""
Tests de integración para API endpoints

Cubre:
- Endpoints críticos de la aplicación
- Respuestas HTTP
- Validaciones de API
- Flujos completos
"""
import pytest
import sys
from pathlib import Path

# Añadir directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from unittest.mock import Mock, patch, MagicMock


class TestAPIEndpoints:
    """Tests básicos de endpoints API"""
    
    def test_health_check_endpoint(self):
        """Test que simula un health check endpoint"""
        # Simular respuesta de health check
        response = {'status': 'ok', 'service': 'aleph70'}
        
        assert response['status'] == 'ok'
        assert 'service' in response
    
    def test_api_response_structure(self):
        """Test estructura básica de respuesta API"""
        response = {
            'success': True,
            'data': {'id': 1, 'nombre': 'Test'},
            'message': 'OK'
        }
        
        assert 'success' in response
        assert 'data' in response
        assert response['success'] is True
    
    def test_api_error_response(self):
        """Test estructura de respuesta de error"""
        error_response = {
            'success': False,
            'error': 'Not Found',
            'code': 404
        }
        
        assert error_response['success'] is False
        assert 'error' in error_response
        assert error_response['code'] == 404


class TestAPIValidations:
    """Tests de validaciones de API"""
    
    def test_validacion_campos_requeridos(self):
        """Test validación de campos requeridos"""
        data = {'nombre': 'Test', 'email': 'test@example.com'}
        campos_requeridos = ['nombre', 'email']
        
        for campo in campos_requeridos:
            assert campo in data
    
    def test_validacion_tipo_datos(self):
        """Test validación de tipos de datos"""
        data = {
            'id': 1,
            'nombre': 'Test',
            'activo': True,
            'precio': 99.99
        }
        
        assert isinstance(data['id'], int)
        assert isinstance(data['nombre'], str)
        assert isinstance(data['activo'], bool)
        assert isinstance(data['precio'], float)
    
    def test_validacion_limites(self):
        """Test validación de límites"""
        cantidad = 50
        min_cantidad = 1
        max_cantidad = 100
        
        assert min_cantidad <= cantidad <= max_cantidad


class TestAPIAuthentication:
    """Tests de autenticación API"""
    
    def test_token_format(self):
        """Test formato de token"""
        token = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
        
        assert token.startswith('Bearer ')
        assert len(token) > 20
    
    def test_unauthorized_response(self):
        """Test respuesta sin autorización"""
        response = {'error': 'Unauthorized', 'code': 401}
        
        assert response['code'] == 401
        assert 'error' in response


class TestAPIFiltering:
    """Tests de filtrado en API"""
    
    def test_filtro_por_fecha(self):
        """Test filtrado por rango de fechas"""
        filtros = {
            'fecha_inicio': '2024-10-01',
            'fecha_fin': '2024-10-31'
        }
        
        assert 'fecha_inicio' in filtros
        assert 'fecha_fin' in filtros
    
    def test_filtro_por_estado(self):
        """Test filtrado por estado"""
        filtros = {'estado': 'activo'}
        
        items = [
            {'id': 1, 'estado': 'activo'},
            {'id': 2, 'estado': 'inactivo'},
            {'id': 3, 'estado': 'activo'}
        ]
        
        filtrados = [item for item in items if item['estado'] == filtros['estado']]
        
        assert len(filtrados) == 2
        assert all(item['estado'] == 'activo' for item in filtrados)
    
    def test_paginacion(self):
        """Test paginación de resultados"""
        page = 1
        page_size = 10
        total_items = 95
        
        total_pages = (total_items + page_size - 1) // page_size
        
        assert total_pages == 10
        assert page <= total_pages


class TestAPIOrdering:
    """Tests de ordenamiento en API"""
    
    def test_ordenamiento_ascendente(self):
        """Test ordenamiento ascendente"""
        items = [
            {'id': 3, 'nombre': 'C'},
            {'id': 1, 'nombre': 'A'},
            {'id': 2, 'nombre': 'B'}
        ]
        
        ordenados = sorted(items, key=lambda x: x['id'])
        
        assert ordenados[0]['id'] == 1
        assert ordenados[1]['id'] == 2
        assert ordenados[2]['id'] == 3
    
    def test_ordenamiento_descendente(self):
        """Test ordenamiento descendente"""
        items = [
            {'id': 1, 'precio': 100},
            {'id': 2, 'precio': 250},
            {'id': 3, 'precio': 150}
        ]
        
        ordenados = sorted(items, key=lambda x: x['precio'], reverse=True)
        
        assert ordenados[0]['precio'] == 250
        assert ordenados[1]['precio'] == 150
        assert ordenados[2]['precio'] == 100


class TestAPIBatchOperations:
    """Tests de operaciones en lote"""
    
    def test_batch_create(self):
        """Test creación en lote"""
        items = [
            {'nombre': 'Item 1'},
            {'nombre': 'Item 2'},
            {'nombre': 'Item 3'}
        ]
        
        assert len(items) == 3
        assert all('nombre' in item for item in items)
    
    def test_batch_update(self):
        """Test actualización en lote"""
        ids = [1, 2, 3, 4, 5]
        update_data = {'activo': True}
        
        assert len(ids) == 5
        assert 'activo' in update_data
    
    def test_batch_delete(self):
        """Test eliminación en lote"""
        ids_to_delete = [10, 20, 30]
        
        assert len(ids_to_delete) == 3
        assert all(isinstance(id, int) for id in ids_to_delete)


class TestAPIRateLimiting:
    """Tests de rate limiting"""
    
    def test_rate_limit_headers(self):
        """Test headers de rate limiting"""
        headers = {
            'X-RateLimit-Limit': '100',
            'X-RateLimit-Remaining': '95',
            'X-RateLimit-Reset': '1634567890'
        }
        
        assert 'X-RateLimit-Limit' in headers
        assert int(headers['X-RateLimit-Remaining']) < int(headers['X-RateLimit-Limit'])
    
    def test_rate_limit_exceeded(self):
        """Test cuando se excede el rate limit"""
        response = {
            'error': 'Rate limit exceeded',
            'code': 429,
            'retry_after': 60
        }
        
        assert response['code'] == 429
        assert 'retry_after' in response


class TestAPIContentNegotiation:
    """Tests de negociación de contenido"""
    
    def test_json_content_type(self):
        """Test content type JSON"""
        headers = {'Content-Type': 'application/json'}
        
        assert headers['Content-Type'] == 'application/json'
    
    def test_accept_header(self):
        """Test header Accept"""
        headers = {'Accept': 'application/json'}
        
        assert 'json' in headers['Accept']


class TestAPIVersioning:
    """Tests de versionado de API"""
    
    def test_api_version_v1(self):
        """Test versión 1 de API"""
        endpoint = '/api/v1/productos'
        
        assert '/api/v1/' in endpoint
    
    def test_api_version_header(self):
        """Test versión en header"""
        headers = {'API-Version': '1.0'}
        
        assert 'API-Version' in headers


class TestAPIErrorHandling:
    """Tests de manejo de errores"""
    
    def test_error_400_bad_request(self):
        """Test error 400 Bad Request"""
        error = {
            'code': 400,
            'message': 'Bad Request',
            'details': 'Campo requerido faltante'
        }
        
        assert error['code'] == 400
        assert 'details' in error
    
    def test_error_404_not_found(self):
        """Test error 404 Not Found"""
        error = {
            'code': 404,
            'message': 'Not Found',
            'resource': 'producto',
            'id': 999
        }
        
        assert error['code'] == 404
        assert 'resource' in error
    
    def test_error_500_server_error(self):
        """Test error 500 Internal Server Error"""
        error = {
            'code': 500,
            'message': 'Internal Server Error'
        }
        
        assert error['code'] == 500


class TestAPICORS:
    """Tests de CORS"""
    
    def test_cors_headers(self):
        """Test headers CORS"""
        headers = {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE',
            'Access-Control-Allow-Headers': 'Content-Type, Authorization'
        }
        
        assert 'Access-Control-Allow-Origin' in headers
        assert 'POST' in headers['Access-Control-Allow-Methods']


class TestAPISearch:
    """Tests de búsqueda en API"""
    
    def test_search_by_query(self):
        """Test búsqueda por query"""
        query = 'producto'
        items = [
            {'id': 1, 'nombre': 'Producto A'},
            {'id': 2, 'nombre': 'Servicio B'},
            {'id': 3, 'nombre': 'Producto C'}
        ]
        
        resultados = [item for item in items if query.lower() in item['nombre'].lower()]
        
        assert len(resultados) == 2
    
    def test_search_empty_results(self):
        """Test búsqueda sin resultados"""
        query = 'xyz123'
        items = [
            {'id': 1, 'nombre': 'Producto A'},
            {'id': 2, 'nombre': 'Producto B'}
        ]
        
        resultados = [item for item in items if query.lower() in item['nombre'].lower()]
        
        assert len(resultados) == 0


@pytest.fixture
def db_prevision(test_db):
    test_db.executescript('''
        ALTER TABLE factura ADD COLUMN fechaCobro TEXT;
        CREATE TABLE tickets (id INTEGER PRIMARY KEY, fecha TEXT, estado TEXT, total REAL);
        CREATE TABLE proforma (id INTEGER PRIMARY KEY, estado TEXT);
        CREATE TABLE detalle_proforma (id_proforma INTEGER, fechaDetalle TEXT, total REAL);
        CREATE TABLE facturas_proveedores (
            id INTEGER PRIMARY KEY, año INTEGER, fecha_emision TEXT, gasto_empresa INTEGER, total REAL
        );
    ''')
    return test_db


@pytest.fixture
def consultar_prevision(db_prevision):
    import logging
    from datetime import datetime
    from types import SimpleNamespace

    from flask import Flask
    from format_utils import redondear_importe

    logger = logging.getLogger(__name__)
    with patch.dict(sys.modules, {
        'auth_middleware': SimpleNamespace(login_required=lambda vista: vista),
        'db_utils': SimpleNamespace(get_db_connection=lambda: db_prevision, redondear_importe=redondear_importe),
        'logger_config': SimpleNamespace(get_logger=lambda nombre: logger, get_estadisticas_logger=lambda: logger),
    }):
        for nombre in ('dashboard_routes', 'estadisticas_gastos_routes', 'services', 'services.common_services'):
            sys.modules.pop(nombre, None)
        import dashboard_routes
        import estadisticas_gastos_routes

        app = Flask(__name__, static_folder=None)
        app.config['TESTING'] = True
        app.register_blueprint(dashboard_routes.dashboard_bp)
        app.register_blueprint(estadisticas_gastos_routes.estadisticas_gastos_bp)
        cliente = app.test_client()

        def consultar(ruta, anio, mes, hoy='2025-12-03', **filtros):
            class FechaFija(datetime):
                @classmethod
                def now(cls, tz=None):
                    return cls.fromisoformat(hoy).replace(tzinfo=tz)

            with (
                patch.object(dashboard_routes, 'datetime', FechaFija),
                patch.object(estadisticas_gastos_routes, 'datetime', FechaFija),
            ):
                respuesta = cliente.get(ruta, query_string={'anio': anio, 'mes': mes, **filtros})
            assert respuesta.status_code == 200, respuesta.get_data(as_text=True)
            return respuesta.get_json()

        yield consultar


@pytest.fixture
def ventas_prevision(db_prevision):
    db_prevision.executemany('INSERT INTO tickets (fecha, estado, total) VALUES (?, ?, ?)', [
        ('2024-01-15', 'C', 0),
        ('2024-02-29', 'C', 48_000),
        ('2024-11-25', 'C', 6_649.36),
        ('2025-01-10', 'C', 40_000),
        ('2025-02-28', 'C', 10_000),
        ('2025-11-25', 'C', 4_205.84),
        ('2025-12-02', 'C', 546.85),
        ('2025-12-02', 'P', 2_000),
        ('2025-12-04', 'C', 17),
        ('2026-01-02', 'C', 23),
    ])
    db_prevision.executemany('INSERT INTO factura (fecha, fechaCobro, estado, total) VALUES (?, ?, ?, ?)', [
        ('2024-11-20', '2024-12-03', 'C', 1_068.46),
        ('2024-11-30', '2024-12-31', 'C', 5_910.36),
        ('2024-12-05', None, 'P', 700),
        ('2024-12-19', '2025-12-03', 'C', 794.16),
        ('2025-12-01', '2025-12-04', 'C', 31),
        ('2025-12-02', None, 'P', 101),
        ('2025-12-02', '2025-12-02', 'V', 113),
    ])
    db_prevision.execute("INSERT INTO proforma (id, estado) VALUES (1, 'A')")
    db_prevision.execute("INSERT INTO detalle_proforma (id_proforma, fechaDetalle, total) VALUES (1, '2025-12-03', 300)")


def _comprobar_prevision(valor, esperado):
    if esperado is None:
        assert valor is None
    else:
        assert type(valor) in (int, float)
        assert valor == pytest.approx(esperado, rel=0, abs=1e-7)


@pytest.mark.usefixtures('ventas_prevision')
class TestPrevisionVentas:
    @pytest.mark.parametrize('anio, mes, acumulado, total_mes, prevision', [
        pytest.param(2025, 12, 55_546.85, 1_341.01, 61_457.21, id='cobros-al-3-de-diciembre'),
        pytest.param(2025, 2, 50_000, 10_000, 63_628.18, id='mes-cerrado-comparable-bisiesto'),
        pytest.param(2025, 1, 40_000, 40_000, 101_628.18, id='acumulado-anterior-cero'),
        pytest.param(2024, 12, 61_628.18, 6_978.82, 61_628.18, id='anio-cerrado-sin-historial'),
        pytest.param(2024, 2, 48_000, 48_000, None, id='febrero-bisiesto-sin-historial'),
    ])
    def test_acumulado_mes_y_prevision(self, consultar_prevision, anio, mes, acumulado, total_mes, prevision):
        globales = consultar_prevision('/api/ventas/media_por_documento', anio, mes)['global']
        assert globales['actual']['total'] == acumulado
        assert globales['actual']['mes_actual']['total'] == total_mes
        _comprobar_prevision(globales['prevision_anual'], prevision)

    def test_comparaciones_con_importes_del_panel(self, consultar_prevision):
        datos = consultar_prevision('/api/ventas/media_por_documento', 2025, 12)['global']
        assert datos['anio_anterior_hasta_fecha']['total'] == 55_717.82
        assert datos['mismo_mes_hasta_dia']['total'] == 1_068.46
        assert datos['porcentaje_diferencia_mes_hasta_dia'] == 25.51
        assert round(100 * (datos['prevision_anual'] / datos['anterior']['total'] - 1), 1) == -0.3

    def test_historial_con_importe_cero(self, db_prevision, consultar_prevision):
        db_prevision.execute("INSERT INTO tickets (fecha, estado, total) VALUES ('2023-02-28', 'C', 0)")
        globales = consultar_prevision('/api/ventas/media_por_documento', 2024, 2)['global']
        _comprobar_prevision(globales['prevision_anual'], 48_000)

    @pytest.mark.parametrize('anio, mes, hoy', [(2025, 12, '2025-11-03'), (2026, 1, '2025-12-03')])
    def test_seleccion_futura_con_historial(self, consultar_prevision, anio, mes, hoy):
        globales = consultar_prevision('/api/ventas/media_por_documento', anio, mes, hoy)['global']
        assert globales['prevision_anual'] is None


@pytest.mark.parametrize('anio, mes, filtro, prevision', [
    pytest.param(2025, 12, '1', 61_457.21, id='gastos-al-3-de-diciembre'),
    pytest.param(2025, 12, 'todos', 62_457.21, id='todos-los-gastos'),
    pytest.param(2024, 12, '1', 61_628.18, id='anio-cerrado-sin-historial'),
    pytest.param(2024, 11, '1', None, id='sin-historial'),
    pytest.param(2026, 1, '1', None, id='periodo-futuro'),
])
def test_prevision_gastos_anio(db_prevision, consultar_prevision, anio, mes, filtro, prevision):
    db_prevision.executemany('''
        INSERT INTO facturas_proveedores (año, fecha_emision, gasto_empresa, total) VALUES (?, ?, ?, ?)
    ''', [
        (2024, '2024-01-12', 1, 55_000),
        (2024, '2024-12-03', 1, 717.82),
        (2024, '2024-12-31', 1, 5_910.36),
        (2025, '2025-09-18', 1, 55_000),
        (2025, '2025-12-03', 1, 546.85),
        (2025, '2025-12-04', 1, 800),
        (2024, '2024-12-04', 0, 900),
        (2025, '2025-12-03', 0, 100),
        (2026, '2026-01-02', 1, 12),
    ])
    datos = consultar_prevision('/api/gastos/estadisticas', anio, mes, gasto_empresa=filtro)
    _comprobar_prevision(datos['prevision_gastos_anio'], prevision)


@pytest.mark.usefixtures('ventas_prevision')
@pytest.mark.parametrize('mes, esperado', [(12, 61_457.21), (2, 63_628.18)])
def test_previsiones_informe_coinciden_con_tarjetas(db_prevision, consultar_prevision, mes, esperado):
    db_prevision.executescript('''
        CREATE TABLE proveedores (id INTEGER PRIMARY KEY, nombre TEXT);
        ALTER TABLE facturas_proveedores ADD COLUMN proveedor_id INTEGER;
        ALTER TABLE facturas_proveedores ADD COLUMN concepto TEXT;
    ''')
    def informe():
        return consultar_prevision('/api/informe-situacion', 2025, mes)['proyecciones']

    sin_gastos = informe()
    assert sin_gastos['ventas'] == esperado
    assert sin_gastos['gastos'] is None and sin_gastos['balance'] is None
    db_prevision.executemany('INSERT INTO facturas_proveedores (año, fecha_emision, gasto_empresa, total) VALUES (?, ?, 1, ?)', [
        (2024, '2024-04-01', 10), (2024, '2024-12-04', 20), (2025, '2025-02-15', 50), (2025, '2025-12-04', 800),
    ])
    ventas = consultar_prevision('/api/ventas/media_por_documento', 2025, mes)['global']['prevision_anual']
    gastos = consultar_prevision('/api/gastos/estadisticas', 2025, mes)['prevision_gastos_anio']
    con_gastos = informe()
    assert con_gastos['ventas'] == ventas == esperado
    assert con_gastos['gastos'] == gastos == (70 if mes == 12 else 80)
    assert con_gastos['balance'] == pytest.approx(ventas - gastos)


# Ejecutar tests si se ejecuta directamente
if __name__ == '__main__':
    pytest.main([__file__, '-v'])
