import { Notification } from '@eds/vanilla';

// 封装通知创建函数
const CreateNotification = ({
  title,
  description,
  icon = 'icon-check',
  stripeColor = 'green',
  timeout = 5000,
  action = () => {}
}) => {
  new Notification({
    title,
    description,
    icon,
    stripeColor,
    timeout,
    action,
  });
};

// 使用示例
// const myNotification = CreateNotification({
//   title: '通知标题',
//   description: '成功或确认消息',
//   action: () => { console.log('点击动态通知时显示的控制台日志'); },
// });

export default CreateNotification