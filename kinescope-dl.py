import os
import shutil
import click
from urllib.parse import urlparse
from kinescope import KinescopeVideo, KinescopeDownloader


class URLType(click.ParamType):
    name = 'url'

    def convert(self, value, param, ctx):
        try:
            parsed_url = urlparse(value)
            if parsed_url.scheme and parsed_url.netloc:
                return value
            else:
                self.fail(f'Expected valid url. Got {value}', param, ctx)
        except Exception as e:
            self.fail(f'Expected valid url. Got {value}: {e}', param, ctx)


@click.command()
@click.option('--referer', '-r', required=False, help='Referer page URL', type=URLType())
@click.option('--best-quality', is_flag=True, default=False, help='Select best available quality automatically')
@click.option('--temp', default='./temp', help='Temporary directory path', type=click.Path())
@click.option('--no-merge', is_flag=True, default=False, help='Skip merging audio/video')
@click.option('--keep-temp', is_flag=True, default=False, help='Do not delete temp files after download')
@click.option('--ffmpeg-path', default='ffmpeg', help='Path to ffmpeg', type=click.Path())
@click.option('--mp4decrypt-path', default='mp4decrypt', help='Path to mp4decrypt', type=click.Path())
@click.argument('input_url', type=URLType())
@click.argument('output_file', type=click.Path())
def main(referer, best_quality, temp, no_merge, keep_temp, ffmpeg_path, mp4decrypt_path, input_url, output_file):
    print('🎬 Kinescope Downloader')
    kinescope_video = KinescopeVideo(url=input_url, referer_url=referer)
    downloader = KinescopeDownloader(kinescope_video, temp, ffmpeg_path, mp4decrypt_path)

    resolutions = downloader.get_resolutions()
    for i, r in enumerate(resolutions):
        print(f"{i + 1}) {r[1]}p — {r[0]}")
    
    chosen = resolutions[-1] if best_quality else resolutions[int(input("🎥 Выберите качество > ")) - 1]
    print(f"✅ Выбрано: {chosen[1]}p ({chosen[0]})")

    print("\n⬇️  Скачивание сегментов...")
    downloader.download(output_file, chosen, skip_merge=no_merge)

    if no_merge:
        print("🚫 Объединение отключено (--no-merge)")
    else:
        print("🔗 Видео и аудио успешно объединены!")

    if not keep_temp:
        print("🧹 Удаление временных файлов...")
        try:
            shutil.rmtree(temp)
        except Exception as e:
            print(f"⚠️ Не удалось удалить временные файлы: {e}")
    else:
        print("📁 Временные файлы сохранены (--keep-temp)")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Прервано пользователем")
