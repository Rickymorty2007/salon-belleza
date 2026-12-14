# Web de Higueral Restaurante

- **`higueral-completa.html`**: la web en un solo archivo, con las fotos dentro. Es el que hay que abrir o enviar.
- **`index.html` + `img/`**: la versión de trabajo, para editar. Las fotos solo se ven si la carpeta `img/` está al lado.

Después de editar `index.html`, regenera el archivo completo con `python3 empaqueta.py .` desde esta carpeta.

## Fotos
Las fotos de `img/` están recortadas de capturas de Instagram y Google, así que tienen poca resolución.
Para publicar la web conviene cambiarlas por los originales, usando el mismo nombre de archivo:
`entrada.jpg`, `fachada.jpg`, `comedor.jpg`, `gambas.jpg`, `zamburinas.jpg`, `quesos.jpg`, `pecado-rojo.jpg`,
`sour.jpg`, `coctel-tropical.jpg`, `lampara.jpg`, `salon-dorado.jpg`, `mesa.jpg`, `navidad.jpg`.
El logotipo está en PNG transparente: `logo-crema`, `wordmark-crema` y `hoja-*`.

## Datos
El bloque `const DATOS` al principio del `<script>` contiene el horario de Google, las horas de reserva y la fecha de la cuenta atrás de Navidad.
La sección de Navidad está marcada en el HTML para borrarla cuando pasen las fiestas.
