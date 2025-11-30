import React from 'react';
import Layout from '@theme-original/Layout';
import RAGChatbot from '@site/src/theme/RAGChatbot';

export default function LayoutWrapper(props) {
  return (
    <>
      <Layout {...props} />
      <RAGChatbot />
    </>
  );
}