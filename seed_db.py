import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'editorial_platform.settings')
django.setup()

from django.contrib.auth.models import User
from editorial.models import Category, Tag, Article, Comment

def seed():
    print("Iniciando la siembra de la base de datos...")
    
    # 1. Crear usuarios de prueba
    # Redactor
    redactor, _ = User.objects.get_or_create(username='elena_valdes', email='elena@puntocritico.com')
    redactor.set_password('testpass123')
    redactor.first_name = 'Elena'
    redactor.last_name = 'Valdés'
    redactor.save()
    
    # Revisor / Editor
    revisor, _ = User.objects.get_or_create(username='editor_jefe', email='editor@puntocritico.com', is_staff=True, is_superuser=True)
    revisor.set_password('testpass123')
    revisor.first_name = 'Tomás'
    revisor.last_name = 'Herrera'
    revisor.save()
    
    print("Usuarios de prueba creados.")

    # 2. Crear Categorías
    cat_politica, _ = Category.objects.get_or_create(name="Política")
    cat_cultura, _ = Category.objects.get_or_create(name="Cultura")
    cat_ciencia, _ = Category.objects.get_or_create(name="Ciencia")
    cat_opinion, _ = Category.objects.get_or_create(name="Opinión")
    
    print("Categorías creadas.")

    # 3. Crear Tags
    tag_tech, _ = Tag.objects.get_or_create(name="Tecnología")
    tag_filo, _ = Tag.objects.get_or_create(name="Filosofía")
    tag_memo, _ = Tag.objects.get_or_create(name="Memoria")
    tag_geopol, _ = Tag.objects.get_or_create(name="Geopolítica")
    
    # 4. Crear Artículos
    # Artículo 1 (Destacado en portada - Política)
    art1, created1 = Article.objects.get_or_create(
        title="La Reinvención del Diálogo Civil en la Era de la Algoritmia",
        defaults={
            'lead_text': "Exploramos cómo las nuevas estructuras de gobernanza digital están desafiando los fundamentos de la democracia tradicional, proponiendo un modelo donde el rigor periodístico actúa como el único contrapeso real frente a la desinformación masiva.",
            'content': "En el umbral de la tercera década del siglo XXI, nos encontramos inmersos en una paradoja tecnológica sin precedentes. Mientras nuestras vidas se digitalizan hasta el último átomo de experiencia, resurge con una fuerza telúrica el deseo por lo tangible. No es una simple nostalgia retroalimentada por el mercado de lo 'vintage', sino una respuesta neurobiológica a la saturación de la inmediatez.\n\nLa memoria, tal como la entendíamos, ha dejado de ser un proceso de almacenamiento interno para convertirse en una serie de punteros hacia servidores remotos. El 'donde' ha sustituido al 'qué'. Sin embargo, el objeto físico —el papel rugoso de una edición dominical, el clic mecánico de una cámara Leica— ofrece un anclaje sensorial que la pantalla, por muy Retina que sea, no logra replicar.",
            'author': redactor,
            'category': cat_politica,
            'image_url': "https://lh3.googleusercontent.com/aida-public/AB6AXuCXk0haWvgy8_r6GupjSYhulMMWwsH38lfp6nUGkreLrGf4Gk4OWIzch4LZ3d2pRMRJ5rTQ65XF0uCClzadqftxW1eLqlJoa2eJfZ5v4UYq1e_n8DtK-eNrYmtCveLWiKkyZ_ksRCpznSWw1yzWDZnZT2Z2CYCc2cuuOliLaQmkWiD6NRFRKPiSNB9mLy6GM9pAFkHIYo1TSfH8Qlx7sbfP_EFWaOIjcwslcPF7rCGwH2p1HZQkQa5I",
            'read_time': 15,
            'is_featured': True,
            'status': 'published'
        }
    )
    if created1:
        art1.tags.add(tag_tech, tag_filo)
        
    # Artículo 2 (Ciencia)
    art2, created2 = Article.objects.get_or_create(
        title="Fusión Nuclear: El amanecer de la energía inagotable",
        defaults={
            'lead_text': "Los últimos experimentos en el reactor ITER sugieren que estamos a menos de una década de la viabilidad comercial.",
            'content': "La búsqueda de una fuente de energía limpia, segura y prácticamente inagotable ha dado un paso de gigante esta semana. Científicos e ingenieros del consorcio internacional ITER han logrado estabilizar un plasma a temperaturas superiores a las del núcleo del Sol durante un período récord.\n\nEste hito acerca de manera decisiva la posibilidad de recrear en la Tierra las reacciones físicas que alimentan a las estrellas. A diferencia de la fisión nuclear tradicional, la fusión no produce residuos radiactivos de larga vida ni conlleva riesgos de accidentes catastróficos, posicionándose como la solución definitiva a la crisis energética planetaria.",
            'author': redactor,
            'category': cat_ciencia,
            'image_url': "https://lh3.googleusercontent.com/aida-public/AB6AXuBRcsNdfz5w3XElQP-FSIMvohB1-j7-8nIXCcL_tqhQnuIF5eCf8kjhPZD_FxWxLD8kcVT0NTiEtiWVgW_HskpiynXe9MUoPg3OekzarKfiqG9mYax6cwy1pQyN-sr5VfEcSh627kuHF0Tm_-SL6k_NXcixE_ymt_1BloZIWh0v-XLGJQ7z1PDBqJlLb-rOsazhAU-oKpodm7iHLGYp6GL90lP0yhzQP6usiVsDBmfYiolbHSxYQ9UI",
            'read_time': 8,
            'status': 'published'
        }
    )
    if created2:
        art2.tags.add(tag_tech)

    # Artículo 3 (Cultura)
    art3, created3 = Article.objects.get_or_create(
        title="Museos en Crisis: ¿Es necesaria la presencia física?",
        defaults={
            'lead_text': "El debate sobre la digitalización de las grandes galerías divide a curadores y entusiastas del arte clásico.",
            'content': "La digitalización masiva y los recorridos virtuales han transformado el acceso global a las obras maestras del arte. Sin embargo, surge la pregunta de si la experiencia puramente visual de una pantalla puede reemplazar la contemplación real del óleo y el lienzo en un espacio físico tridimensional.\n\nExpertos en museografía advierten que el aura de la obra original se disuelve en el pixelado digital. Visitar un museo no es solo mirar imágenes, sino participar en un recorrido espacial, sonoro y atmosférico que otorga sentido e intimidad a la experiencia estética.",
            'author': redactor,
            'category': cat_cultura,
            'image_url': "https://lh3.googleusercontent.com/aida-public/AB6AXuAgO-IJmVhKiMlEFPfQ0A6RpnoV-42JJw8fGsQYQIFaS38dmAhTx8ShEhCbqM8av-VqYyAoNyGZTfNvsSFCiuXDv1BunCNySI8ZvUnHNcAD07uNPw4z4ogwKG8CQGjZHB8GZH-qKAI0jgb6PfpdzeBNoEnrYUBgVhin-u9xm2JFbjOCY5lITcrSSVP1j_59LDmyYwosIg8DSoB3p-bl1xQOI4bfl4cX49eJcLt4ShDguZju1ZW4hx3T",
            'read_time': 10,
            'status': 'published'
        }
    )
    if created3:
        art3.tags.add(tag_filo, tag_memo)

    # Artículo 4 (Pendiente de Revisión)
    art4, created4 = Article.objects.get_or_create(
        title="El impacto de la inteligencia artificial en las elecciones europeas",
        defaults={
            'lead_text': "Analizamos cómo la proliferación de deepfakes y bots inteligentes amenaza con polarizar aún más el electorado en el próximo ciclo comicial.",
            'content': "La tecnología de generación de contenido por inteligencia artificial ha alcanzado niveles de sofisticación donde es casi imposible diferenciar el contenido genuino del manipulado. De cara a los próximos comicios de la Unión Europea, diversos grupos de ciberseguridad alertan sobre campañas automatizadas diseñadas para influir en la intención de voto.\n\nLa respuesta a este desafío no puede ser puramente legislativa, sino que exige el fortalecimiento de la curaduría editorial y la alfabetización digital de la población.",
            'author': redactor,
            'category': cat_politica,
            'image_url': "https://lh3.googleusercontent.com/aida-public/AB6AXuCs9Wls2PjYhsWUyI3_pyEVVETcQZlV_0xKsfMiDHzIUnm17FfxxL0RUsqmL4ZcQjOD6Bk7oqt_dcHLLfN9nOEHN7mA-b6zRwaB-7YvLjISDC6v-0rTpUAg-4PdSHZO1xyHrdg9XmMfLoK4VmwxfAg0zQOO3bmZ3CyXV5mTTuWSWrHM-boOdpyAd8N-xyRVTRrOoVhCjcPtT6cfIdB9-PtvIOSHGdzIhwYrppnlMlXd_5ygo--BxzNN",
            'read_time': 7,
            'status': 'review'
        }
    )
    if created4:
        art4.tags.add(tag_tech, tag_geopol)
        
    print("Artículos semilla creados.")

    # 5. Agregar Comentarios
    if created1:
        Comment.objects.create(
            article=art1,
            user=revisor,
            text="Excelente reflexión. Creo que el concepto de 'ritual' es clave. No solo es el soporte, es la intención que le damos al acto de leer. En digital estamos predispuestos a la interrupción."
        )
        print("Comentarios semilla creados.")
        
    print("¡Base de datos sembrada con éxito!")

if __name__ == '__main__':
    seed()
