// style-pick.js - turn on the drawing style: STORY.style (an id from styles.js), default 10
useStyle(STYLES.find(s => s.id === (STORY.style || 10)) || STYLES[0]);
