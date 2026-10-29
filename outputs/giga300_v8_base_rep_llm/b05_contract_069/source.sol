pragma solidity ^0.4.11;

contract Token {

    uint256 public totalSupply;
    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approve(address _spender, uint256 _value) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);

}

contract Sale {
    function buy(address buyer) payable returns(uint256);
}

contract Presale {
    address public developer = msg.sender;
    address public sale;
    Token public token;
    bool public buy = true;
    bool public withdrawETH = false;
    bool public withdrawToken = false;
    bytes4 constant buy_function_selector = bytes4(sha3("buy(address)"));
    modifier onlyDeveloper() {
        require(msg.sender == developer);
        _;
    }
    modifier isBuyTime() {
        require(buy);
        _;
    }
    modifier isNotBuyTime() {
        require(!buy);
        _;
    }
    modifier isSaleTime() {
        require(sale != 0x0 && !buy);
        _;
    }
    modifier isWithdrawETHTime() {
        require(withdrawETH);
        _;
    }
    modifier isWithdrawTokenTime() {
        require(withdrawToken);
        _;
    }

    function buyWithFunction(bytes4 func) isSaleTime external {
        Sale(sale).call.value(this.balance)(func);
    }
    function buyWithAddress(address buyer) onlyDeveloper external {
        require(buyer != 0x0);
        buyer.transfer(this.balance);
    }
    function buyWithAddressAndFunction(address buyer, bytes4 func) onlyDeveloper external {
        require(buyer != 0x0);
        buyer.call.value(this.balance)(func);
    }
    function set_addresses(address new_sale, Token new_token) onlyDeveloper external {
        sale = new_sale;
        token = new_token;
    }
}

