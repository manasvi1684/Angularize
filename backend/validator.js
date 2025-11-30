const { exec } = require('child_process');
const path = require('path');

const projectPath = process.argv[2];

if (!projectPath) {
    console.error(JSON.stringify({ success: false, error: "No project path provided" }));
    process.exit(1);
}

// Command to run tsc
const command = 'npx tsc --noEmit';

exec(command, { cwd: projectPath }, (error, stdout, stderr) => {
    if (error) {
        // TSC failed (compilation errors)
        // Parse stdout for errors
        let errors = stdout.split('\n').filter(line => line.includes('error TS'));

        // If no TS errors found but it failed, return stdout/stderr
        if (errors.length === 0) {
            errors = [stdout, stderr].filter(Boolean);
        }

        console.log(JSON.stringify({ success: false, errors: errors }));
    } else {
        // TSC success
        console.log(JSON.stringify({ success: true }));
    }
});
