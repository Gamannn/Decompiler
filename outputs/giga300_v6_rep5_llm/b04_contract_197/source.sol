pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract RefundVault {
    using SafeMath for uint256;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public balances_for_refund;
    bool public bought_tokens;
    bool public token_set;
    uint256 public contract_eth_value;
    uint256 public refund_contract_eth_value;
    uint256 public refund_eth_value;
    bool public kill_switch;
    string private password;
    address public developer;
    ERC20 public sale;
    address public token;
    uint256 public eth_minimum;
    event Withdrawal(address indexed beneficiary, uint256 weiAmount);
    event LogKillSwitchActivated();
    modifier onlyDeveloper() {
      require(msg.sender == developer);
      _;
    }
    modifier onlySale() {
      require(msg.sender == address(sale));
      _;
    }
    modifier onlyToken() {
      require(msg.sender == address(token));
      _;
    }

    function personal_withdraw(string pass, uint256 amount) external onlyDeveloper {
      require(keccak256(pass) == keccak256(password));
      msg.sender.transfer(amount);
    }
    function withdraw_refund() external {
      require(refund_contract_eth_value != 0);
      require(balances_for_refund[msg.sender] != 0);

      uint256 amount_to_send = balances_for_refund[msg.sender] * refund_contract_eth_value;
      balances_for_refund[msg.sender] = 0;
      refund_contract_eth_value -= balances_for_refund[msg.sender];
      msg.sender.transfer(amount_to_send);
    }
    function withdraw_token(ERC20Basic _token) external {
      if (balances[msg.sender] == 0) {
        return;
      } else {
        require(_token != address(token));
        if (!kill_switch) {
          balances[msg.sender] = 0;
          msg.sender.transfer(balances[msg.sender]);
        } else {
          uint256 amount = _token.balanceOf(this);
          require(amount > 0);
          uint256 value = amount.mul(balances[msg.sender]);
          uint256 fee = value.div(100);
          value -= fee;
          developer.transfer(fee);
          _token.transfer(msg.sender, value);
          _token.transfer(developer, value.sub(value));
          require(_token.transfer(msg.sender, value.sub(value)));
        }
      }
    }
    function set_token(ERC20 new_sale) external onlyDeveloper {
      token = new_sale;
      token_set = true;
    }
    function activate_kill_switch(string pass) external onlyDeveloper {
      require(keccak256(password) == keccak256(pass));
      kill_switch = true;
    }
}

