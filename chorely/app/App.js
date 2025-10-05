import { useState } from 'react';
import { View, Text, Button, FlatList } from 'react-native';

export default function App() {
  const [tasks, setTasks] = useState([
    { name: 'Dishes', assignee: null },
    { name: 'Trash', assignee: null },
    { name: 'Vaccum', assignee: null },
  ]);
  const members = ['Uzma', 'A', 'B'];

  function autoAssign() {
    setTasks(tasks.map(t => ({...t, assignee: members[Math.floor(Math.random()*members.length)]})));
  }

  return (
    <View style={{ padding: 24, marginTop: 48 }}>
      <Text style={{ fontSize: 24, marginBottom: 12 }}>Chorely</Text>
      <Button title="Auto-assign" onPress={autoAssign} />
      <FlatList
        style={{ marginTop: 20 }}
        data={tasks}
        keyExtractor={(item) => item.name}
        renderItem={({item}) => <Text>{item.name} → {item.assignee || 'unassigned'}</Text>}
      />
    </View>
  );
}
