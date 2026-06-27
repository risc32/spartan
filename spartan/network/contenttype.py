from enum import Enum
from typing import Optional, Dict


class ContentType(Enum):
    # Text types
    plain = 'text/plain'
    html = 'text/html'
    css = 'text/css'
    csv = 'text/csv'
    icalendar = 'text/calendar'

    # Application types
    js = 'application/javascript'
    json = 'application/json'
    xml = 'application/xml'
    pdf = 'application/pdf'
    zip = 'application/zip'
    gzip = 'application/gzip'
    tar = 'application/x-tar'
    rar = 'application/vnd.rar'
    sevenz = 'application/x-7z-compressed'
    octet_stream = 'application/octet-stream'

    # Images
    jpeg = 'image/jpeg'
    jpg = 'image/jpeg'
    png = 'image/png'
    gif = 'image/gif'
    webp = 'image/webp'
    svg = 'image/svg+xml'
    ico = 'image/x-icon'
    bmp = 'image/bmp'
    tiff = 'image/tiff'

    # Audio
    mp3 = 'audio/mpeg'
    wav = 'audio/wav'
    ogg = 'audio/ogg'
    aac = 'audio/aac'
    flac = 'audio/flac'
    m4a = 'audio/mp4'

    # Video
    mp4 = 'video/mp4'
    mpeg = 'video/mpeg'
    webm = 'video/webm'
    avi = 'video/x-msvideo'
    mov = 'video/quicktime'
    wmv = 'video/x-ms-wmv'
    flv = 'video/x-flv'

    # Fonts
    woff = 'font/woff'
    woff2 = 'font/woff2'
    ttf = 'font/ttf'
    otf = 'font/otf'
    eot = 'application/vnd.ms-fontobject'

    # Documents
    doc = 'application/msword'
    docx = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    xls = 'application/vnd.ms-excel'
    xlsx = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    ppt = 'application/vnd.ms-powerpoint'
    pptx = 'application/vnd.openxmlformats-officedocument.presentationml.presentation'
    odt = 'application/vnd.oasis.opendocument.text'
    ods = 'application/vnd.oasis.opendocument.spreadsheet'
    odp = 'application/vnd.oasis.opendocument.presentation'

    # Special
    form = 'application/x-www-form-urlencoded'
    multipart = 'multipart/form-data'
    none = None

    @classmethod
    def from_extension(cls, extension: str) -> Optional['ContentType']:
        """
        Get ContentType from file extension.

        Args:
            extension: File extension without dot (e.g., 'html', 'jpg')

        Returns:
            ContentType enum member or None if not found
        """
        extension = extension.lower().strip('.')

        # Map extensions to ContentType enum members
        extension_map = {
            # Text
            'txt': cls.plain,
            'text': cls.plain,
            'html': cls.html,
            'htm': cls.html,
            'css': cls.css,
            'csv': cls.csv,
            'ics': cls.icalendar,

            # Application
            'js': cls.js,
            'json': cls.json,
            'xml': cls.xml,
            'pdf': cls.pdf,
            'zip': cls.zip,
            'gz': cls.gzip,
            'tar': cls.tar,
            'rar': cls.rar,
            '7z': cls.sevenz,
            'bin': cls.octet_stream,

            # Images
            'jpg': cls.jpg,
            'jpeg': cls.jpeg,
            'png': cls.png,
            'gif': cls.gif,
            'webp': cls.webp,
            'svg': cls.svg,
            'ico': cls.ico,
            'bmp': cls.bmp,
            'tiff': cls.tiff,
            'tif': cls.tiff,

            # Audio
            'mp3': cls.mp3,
            'wav': cls.wav,
            'ogg': cls.ogg,
            'aac': cls.aac,
            'flac': cls.flac,
            'm4a': cls.m4a,

            # Video
            'mp4': cls.mp4,
            'mpeg': cls.mpeg,
            'm4v': cls.mp4,
            'webm': cls.webm,
            'avi': cls.avi,
            'mov': cls.mov,
            'wmv': cls.wmv,
            'flv': cls.flv,

            # Fonts
            'woff': cls.woff,
            'woff2': cls.woff2,
            'ttf': cls.ttf,
            'otf': cls.otf,
            'eot': cls.eot,

            # Documents
            'doc': cls.doc,
            'docx': cls.docx,
            'xls': cls.xls,
            'xlsx': cls.xlsx,
            'ppt': cls.ppt,
            'pptx': cls.pptx,
            'odt': cls.odt,
            'ods': cls.ods,
            'odp': cls.odp,

            # Archives
            'tar.gz': cls.gzip,
            'tgz': cls.gzip,
        }

        return extension_map.get(extension)

    @classmethod
    def from_filename(cls, filename: str) -> Optional['ContentType']:
        """
        Get ContentType from filename.

        Args:
            filename: Full filename or path

        Returns:
            ContentType enum member or None if not found
        """
        # Extract extension from filename
        if '.' not in filename:
            return None

        # Split by dot and take last part
        extension = filename.rsplit('.', 1)[-1].lower()
        return cls.from_extension(extension)

    @classmethod
    def get_mime_type(cls, value) -> Optional[str]:
        """
        Get MIME type string from ContentType or extension/filename.

        Args:
            value: ContentType enum member, extension string, or filename

        Returns:
            MIME type string or None
        """
        if isinstance(value, ContentType):
            return value.value

        if isinstance(value, str):
            # Try as filename first
            content_type = cls.from_filename(value)
            if content_type:
                return content_type.value

            # Try as extension
            content_type = cls.from_extension(value)
            if content_type:
                return content_type.value

        return None

    @classmethod
    def get_all_extensions(cls) -> Dict[str, str]:
        """
        Get dictionary of all supported extensions and their MIME types.

        Returns:
            Dict with extensions as keys and MIME types as values
        """
        # This is a reverse mapping of from_extension logic
        extensions_map = {}

        # Map from extension to ContentType (reverse of from_extension logic)
        mappings = [
            (['txt', 'text'], cls.plain),
            (['html', 'htm'], cls.html),
            (['css'], cls.css),
            (['csv'], cls.csv),
            (['ics'], cls.icalendar),
            (['js'], cls.js),
            (['json'], cls.json),
            (['xml'], cls.xml),
            (['pdf'], cls.pdf),
            (['zip'], cls.zip),
            (['gz'], cls.gzip),
            (['tar'], cls.tar),
            (['rar'], cls.rar),
            (['7z'], cls.sevenz),
            (['bin'], cls.octet_stream),
            (['jpg', 'jpeg'], cls.jpg),
            (['png'], cls.png),
            (['gif'], cls.gif),
            (['webp'], cls.webp),
            (['svg'], cls.svg),
            (['ico'], cls.ico),
            (['bmp'], cls.bmp),
            (['tiff', 'tif'], cls.tiff),
            (['mp3'], cls.mp3),
            (['wav'], cls.wav),
            (['ogg'], cls.ogg),
            (['aac'], cls.aac),
            (['flac'], cls.flac),
            (['m4a'], cls.m4a),
            (['mp4', 'm4v'], cls.mp4),
            (['mpeg'], cls.mpeg),
            (['webm'], cls.webm),
            (['avi'], cls.avi),
            (['mov'], cls.mov),
            (['wmv'], cls.wmv),
            (['flv'], cls.flv),
            (['woff'], cls.woff),
            (['woff2'], cls.woff2),
            (['ttf'], cls.ttf),
            (['otf'], cls.otf),
            (['eot'], cls.eot),
            (['doc'], cls.doc),
            (['docx'], cls.docx),
            (['xls'], cls.xls),
            (['xlsx'], cls.xlsx),
            (['ppt'], cls.ppt),
            (['pptx'], cls.pptx),
            (['odt'], cls.odt),
            (['ods'], cls.ods),
            (['odp'], cls.odp),
        ]

        for extensions, content_type in mappings:
            for ext in extensions:
                extensions_map[ext] = content_type.value

        return extensions_map

    def is_image(self) -> bool:
        """Check if content type is an image"""
        return self.value and self.value.startswith('image/')

    def is_audio(self) -> bool:
        """Check if content type is audio"""
        return self.value and self.value.startswith('audio/')

    def is_video(self) -> bool:
        """Check if content type is video"""
        return self.value and self.value.startswith('video/')

    def is_text(self) -> bool:
        """Check if content type is text"""
        return self.value and self.value.startswith('text/')

    def is_application(self) -> bool:
        """Check if content type is application"""
        return self.value and self.value.startswith('application/')

    def is_font(self) -> bool:
        """Check if content type is font"""
        return self.value and self.value.startswith('font/')


# Альтернативная функция, если не хотите использовать класс как Enum
def get_content_type_by_extension(extension: str) -> Optional[str]:
    """
    Simple function to get MIME type by file extension.

    Args:
        extension: File extension without dot (e.g., 'html', 'jpg')

    Returns:
        MIME type string or None
    """
    return ContentType.get_mime_type(extension)


def get_content_type_by_filename(filename: str) -> Optional[str]:
    """
    Simple function to get MIME type by filename.

    Args:
        filename: Full filename or path

    Returns:
        MIME type string or None
    """
    return ContentType.get_mime_type(filename)