        user_input = data['user_input']
        system_message = data.get('system_message', 'You are a helpful AI assistant.')
        
        # Call NVIDIA LLM API
        completion = client.chat.completions.create(
            model="meta/llama-3.1-8b-instruct",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_input}
            ],
            temperature=0.7,
            max_tokens=1024,
        )
        
        response_text = completion.choices[0].message.content
        
        return jsonify({
            'success': True,
            'response': response_text,
            'model': 'meta/llama-3.1-8b-instruct'
        })
