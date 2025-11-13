const ffmpeg = require('fluent-ffmpeg');
const ffmpegPath = require('ffmpeg-static');
const ffprobePath = require('ffprobe-static').path;
const path = require('path');

// Set ffmpeg and ffprobe paths
ffmpeg.setFfmpegPath(ffmpegPath);
ffmpeg.setFfprobePath(ffprobePath);

const inputVideo = path.join(__dirname, 'uploads', '7b55430d-5c1d-4ea2-a37d-12a7cd52447e.mov');
const outputVideo = path.join(__dirname, 'uploads', 'edited-video.mp4');

// The new text to overlay
const newText = '⚡ قَــرِيبْ تْــوَلِّــي تَــعْــرَفْ 𝐓𝐫𝐢𝐨𝐌𝐨𝐨𝐝 ⚡';

console.log('Starting video processing...');
console.log('Input:', inputVideo);
console.log('Output:', outputVideo);
console.log('New text:', newText);

// First, let's get video information
ffmpeg.ffprobe(inputVideo, (err, metadata) => {
    if (err) {
        console.error('Error reading video metadata:', err);
        return;
    }
    
    console.log('\nVideo Information:');
    console.log('Duration:', metadata.format.duration, 'seconds');
    console.log('Format:', metadata.format.format_name);
    
    const videoStream = metadata.streams.find(s => s.codec_type === 'video');
    if (videoStream) {
        console.log('Resolution:', videoStream.width + 'x' + videoStream.height);
        console.log('FPS:', eval(videoStream.r_frame_rate));
    }
    
    // Process the video with text overlay
    // We'll add a black box at the bottom with the new text
    const textFilter = `drawbox=y=ih-120:color=black@0.7:width=iw:height=120:t=fill,` +
                      `drawtext=text='${newText}':fontsize=32:fontcolor=white:` +
                      `x=(w-text_w)/2:y=h-80:borderw=2:bordercolor=black`;
    
    ffmpeg(inputVideo)
        .outputOptions([
            '-vf', textFilter,
            '-c:a', 'copy', // Copy audio without re-encoding
            '-preset', 'fast'
        ])
        .output(outputVideo)
        .on('start', (commandLine) => {
            console.log('\nFFmpeg command:', commandLine);
        })
        .on('progress', (progress) => {
            if (progress.percent) {
                console.log('Processing: ' + Math.round(progress.percent) + '% done');
            }
        })
        .on('end', () => {
            console.log('\n✅ Video processing completed successfully!');
            console.log('Output file:', outputVideo);
        })
        .on('error', (err) => {
            console.error('\n❌ Error processing video:', err.message);
        })
        .run();
});
