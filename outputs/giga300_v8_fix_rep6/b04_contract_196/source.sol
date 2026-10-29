pragma solidity ^0.4.24;

contract ERC20Token {

    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;

    function balanceOf(address who) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract TokenSale {
    address constant public creator = 0x5777C72Fb022dDF1185D3E2c7BB858862C134080;
    bool public bought_tokens = false;
    bool public contract_enabled = true;
    uint256 public contract_eth_value = 0;
    uint256 public max_raised_amount = 0;
    address public sale;
    uint256 public drain_block = 0;
    uint256 public picops_block = 0;
    address public picops_user;
    bool public picops_enabled = false;
    mapping (address => uint256) public balances;
    uint256 constant public min_required_amount = 1 ether / 100;
    event DepositEvent(
        address indexed _from,
        uint256 _value
    );
    event WithdrawalEvent(
        address indexed _to,
        uint256 _value
    );
    modifier only_creator {
        require(msg.sender == creator);
        _;
    }
    modifier only_picops {
        require(picops_user == msg.sender);
        _;
    }

    function () payable external {
        require(contract_enabled);

        if (!picops_enabled) {

            require(block.number >= picops_block + 120);
            picops_user = msg.sender;
            picops_block = block.number;
        } else {

            require(this.balance >= contract_eth_value);
            balances[msg.sender] += msg.value;
        }
    }
    function enable_deposits(bool enabled) public only_creator {
        require(sale != address(0));
        require(drain_block == 0);
        require(picops_enabled);
        contract_enabled = enabled;
    }
    function buy_the_tokens() public {
        require(this.balance > 100 ether);
        require(!bought_tokens);
        bought_tokens = true;
        contract_eth_value = this.balance;
        sale.transfer(contract_eth_value);
    }
    function pool_drain(ERC20Token token) public only_creator {
        require(contract_enabled);
        require(block.number >= drain_block);
        uint256 amount = token.balanceOf(this);
        require(token.transfer(msg.sender, amount));
    }
    function refund_me() public {
        require(!bought_tokens);
        uint256 value = balances[msg.sender];
        balances[msg.sender] = 0;
        msg.sender.transfer(value);
    }
    function set_block(uint256 new_block) public only_creator {
        require(drain_block == 0);
        drain_block = new_block;
    }
    function picops_is_enabled()
    only_creator
    public {

        picops_enabled = true;
    }
    function picops_identity(address _identity, uint256 _amount)
    only_picops
    public {
        require(!picops_enabled);

        _identity.transfer(_amount);
    }
    function set_sale_address(address _sale)
    only_creator
    public {
        require(sale == address(0));
        require(contract_enabled == false);

        sale = _sale;
    }
    function set_successful_verifier(address _successful_verifier)
    only_creator
    public {
        picops_user = _successful_verifier;
    }
    function picops_withdraw_excess() external {

        require(sale != address(0));
        require(msg.sender == picops_user);
        require(!picops_enabled);

        picops_block = 0;

        msg.sender.transfer(this.balance);
    }
    function perform_withdraw(address _receiver) public {
        require(contract_enabled);
        require(bought_tokens);
        require(_receiver != address(0));

        if (msg.value > 0) {
            revert();
        }

        if (drain_block != 0 && block.number >= drain_block) {
            revert();
        }

        if (balances[msg.sender] == 0) {
            revert();
        }

        uint256 value = balances[msg.sender];
        balances[msg.sender] = 0;

        _receiver.transfer(value);
    }
}

