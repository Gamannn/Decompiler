pragma solidity ^0.4.18;

contract Sale {
    address public developer;
    Sale public sale;
    Token public token;
    event LogBuy(address indexed _from, uint256 _value);
    modifier onlyDeveloperOrSale() {
        require(msg.sender == developer || msg.sender == address(sale));
        _;
    }

    function buy() external payable {
        require(address(sale) != 0);
        assert(address(sale).send(this.balance));
    }
    function buyWithFunction(bytes4 _functionSelector) external payable {
        require(address(sale) != 0);
        assembly {
            let value := sub(sub(balance, 1), 1)
            if iszero(call(gas, sale, value, calldataload(4), 32, 0, 0)) { revert(0, 0) }
        }
    }
    function buyWithAddress(address _to) external payable onlyDeveloperOrSale {
        require(_to != address(0));

        _to.transfer(this.balance);
    }
    function withdrawETH() external {
        require(msg.sender == developer);

        developer.transfer(this.balance);
    }
    function buyWithAddressAndFunction(address _to, bytes4 _func) external payable onlyDeveloperOrSale {
        assembly {
            if iszero(_to) { revert(0, 0) }
            let value := div(calldataload(4), 1 ether)
            let result := call(gas, _to, balance, add(_func, 0x20), sub(mload(add(_func, 0x40)), 0x20), 0, 0)
            if iszero(result) { revert(0, 0) }
        }
    }
    function set_addresses(Sale _sale, Token _token) external payable onlyDeveloperOrSale {
        sale = _sale;
        token = _token;
    }
    function withdrawToken(address _token) external {
        require(msg.sender == developer);

        if (_token == address(0)) {
            developer.transfer(this.balance);
        } else {
            assert(token.transfer(developer, token.balanceOf(this)));
        }
    }
}

