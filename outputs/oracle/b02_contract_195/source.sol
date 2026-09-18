pragma solidity ^0.5.4;

contract EtherDelta {
    address public  admin;
    address public  feeAccount;
    uint public     feeTake;
    address         etherAddress = address(0x0);
    mapping (address => mapping (address => uint)) public tokens;
    mapping (address => mapping (bytes32 => bool)) public orders;
    mapping (address => mapping (bytes32 => uint)) public orderFills;
    event   Order(   address tokenGet, uint    amountGet, address tokenGive, uint amountGive, uint    expires, uint    nonce, address user);
    event   Cancel(  address tokenGet, uint    amountGet, address tokenGive, uint amountGive, uint    expires, uint    nonce, address user, uint8 v, bytes32 r, bytes32 s);
    event   Trade(   address tokenGet, uint    amountGet, address tokenGive, uint amountGive, address get,     address give);
    event   Deposit( address token,    address user,      uint    amount,    uint balance);
    event   Withdraw(address token,    address user,      uint    amount,    uint balance);
    event   OnFeeAccountChanged(address oldWallet, address newWallet);
    event   OnChangeAdmin(     address oldAmin,    address newAdmin);
    event   OnchangeFee(uint256 oldFee, uint256 newFee);
    event   OnTradeTested(uint256 status);
    modifier onlyAdmin()            { require(msg.sender==admin);   _; }

    function() external
    {
        assert(true==false);
    }
    function    trade(address tokenGet, uint    amountGet,
                                        address tokenGive,
                                        uint    amountGive,
                                        uint    expires,
                                        uint    nonce,
                                        address user,
                                        uint8   v,
                                        bytes32 r,
                                        bytes32 s,
                                        uint    amount)   public
    {
        bytes32 hash = sha256(abi.encodePacked(this, tokenGet, amountGet, tokenGive, amountGive, expires, nonce));

        require
        (
            (orders[user][hash]                                                                             ||
             ecrecover(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash)),v,r,s)==user
            )                                                                                               &&
             block.number <= expires                                                                        &&
             safeAdd(orderFills[user][hash], amount) <= amountGet
        );

        tradeBalances(tokenGet, amountGet, tokenGive, amountGive, user, amount);

        orderFills[user][hash] = safeAdd(orderFills[user][hash], amount);

        emit Trade(tokenGet, amount, tokenGive, amountGive * amount / amountGet, user, msg.sender);
    }
    function    order(  address tokenGet,
                        uint    amountGet,
                        address tokenGive,
                        uint    amountGive,
                        uint    expires,
                        uint    nonce)     public
    {
        bytes32 hash = generateHash(tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        orders[msg.sender][hash] = true;

        emit Order(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender);
    }
    function cancelOrder(address tokenGet,  uint    amountGet,
                                            address tokenGive,
                                            uint    amountGive,
                                            uint    expires,
                                            uint    nonce,
                                            uint8   v,
                                            bytes32 r,
                                            bytes32 s)  public
    {
        bytes32 hash = generateHash(tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        require
        (
             orders[msg.sender][hash]     ||
             ecrecover(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash)),v,r,s)==msg.sender
        );

        orderFills[msg.sender][hash] = amountGet;

        emit Cancel(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, msg.sender, v, r, s);
    }
    function withdraw(uint amount)                      public
    {
        require(tokens[etherAddress][msg.sender]>=amount);

        tokens[etherAddress][msg.sender] = safeSub(tokens[etherAddress][msg.sender], amount);

        msg.sender.transfer(amount);

        emit Withdraw(etherAddress, msg.sender, amount, tokens[etherAddress][msg.sender]);
    }
    function depositToken(address token, uint amount)   public
    {

        require(token!=address(0x0));

        if (!ERC20(token).transferFrom(msg.sender, address(this), amount))
        {
            assert(true==false);
        }

        tokens[token][msg.sender] = safeAdd(tokens[token][msg.sender], amount);

        emit Deposit(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function amountFilled(address tokenGet, uint    amountGet,
                                            address tokenGive,
                                            uint    amountGive,
                                            uint    expires,
                                            uint    nonce,
                                            address user,
                                            uint8   v,
                                            bytes32 r,
                                            bytes32 s) public  returns(uint)
    {
        bytes32 hash = generateHash(tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        return orderFills[user][hash];
    }
    function    testTrade(address tokenGet, uint amountGet,
                                            address tokenGive,
                                            uint amountGive,
                                            uint expires,
                                            uint nonce,
                                            address user,
                                            uint8 v,
                                            bytes32 r,
                                            bytes32 s,
                                            uint amount,
                                            address sender) public   returns(bool)
    {
        if (!(tokens[tokenGet][sender] >= amount &&
            availableVolume(tokenGet, amountGet, tokenGive, amountGive, expires, nonce, user, v, r, s) >= amount))
        {
            emit OnTradeTested(0);
            return false;
        }

        emit OnTradeTested(1);
        return true;
    }
    function changeFeeAccount(address newWallet) onlyAdmin     public
    {
        emit OnFeeAccountChanged(feeAccount, newWallet);

        feeAccount = newWallet;
    }
    function changeFeeTake(uint newFee)    onlyAdmin           public
    {
        require(newFee<30000000000000000000);

        emit OnchangeFee(feeTake, newFee);

        feeTake = newFee;
    }
    function changeAdmin(address newAdmin)    onlyAdmin    public
    {
        emit OnChangeAdmin(admin, newAdmin);

        admin = newAdmin;
    }
    function withdrawToken(address token, uint amount)  public
    {
        require(token!=address(0x0));

        if (tokens[token][msg.sender] < amount)     assert(true==false);

        tokens[token][msg.sender] = safeSub(tokens[token][msg.sender], amount);

        if (!ERC20(token).transfer(msg.sender, amount)) assert(true==false);

        emit Withdraw(token, msg.sender, amount, tokens[token][msg.sender]);
    }
    function deposit() payable                          public
    {
        tokens[etherAddress][msg.sender] = safeAdd(tokens[etherAddress][msg.sender], msg.value);

        emit Deposit(etherAddress, msg.sender, msg.value, tokens[etherAddress][msg.sender]);
    }
    function balanceOf(address token, address user)     public view returns (uint)
    {
        return tokens[token][user];
    }
    function    availableVolume(address tokenGet,   uint    amountGet,
                                                    address tokenGive,
                                                    uint    amountGive,
                                                    uint    expires,
                                                    uint    nonce,
                                                    address user,
                                                    uint8   v,
                                                    bytes32 r,
                                                    bytes32 s)  public  view returns(uint)
    {
        bytes32 hash = generateHash(tokenGet, amountGet, tokenGive, amountGive, expires, nonce);

        if
        (!(
            (orders[user][hash]                                                                             ||
             ecrecover(keccak256(abi.encodePacked("\x19Ethereum Signed Message:\n32", hash)),v,r,s)==user)  &&
             block.number <= expires
        ))
        {
            return 0;
        }

        uint available1 = safeSub(amountGet, orderFills[user][hash]);
        uint available2 = safeMul(tokens[tokenGive][user], amountGet) / amountGive;

        if (available1<available2) return available1;

        return available2;
    }
}
