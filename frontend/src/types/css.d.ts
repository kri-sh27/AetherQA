// Type declarations for CSS files
declare module '*.css' {
  const content: { [className: string]: string };
  export default content;
}

// For global CSS imports
declare module '*.css' {
  const content: string;
  export default content;
}